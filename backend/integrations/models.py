from __future__ import annotations

import csv
import io
import json
import mimetypes
import time
from pathlib import Path
from typing import Any, Protocol
from urllib.parse import urlparse

import paramiko
import requests
from django.core.exceptions import ValidationError
from django.core.files.base import ContentFile
from django.db import models
from django.utils import timezone
from django.utils.text import slugify


class SupportsGet(Protocol):
    def get(self, url: str, timeout: float) -> Any: ...


class ExternalFeed(models.Model):
    class ConnectionType(models.TextChoices):
        HTTP = 'http', 'HTTP(S)'
        SFTP = 'sftp', 'SFTP'

    class DataFormat(models.TextChoices):
        AUTO = 'auto', 'Otomatik algıla'
        JSON = 'json', 'JSON'
        CSV = 'csv', 'CSV'
        TEXT = 'text', 'Düz metin'
        BINARY = 'binary', 'Dosya'

    source_name = models.CharField(max_length=120, verbose_name='Kaynak Adı')
    connection_type = models.CharField(
        max_length=16,
        choices=ConnectionType.choices,
        default=ConnectionType.HTTP,
        verbose_name='Bağlantı Tipi',
    )
    endpoint = models.URLField(verbose_name='API Uç Noktası', blank=True)
    data_format = models.CharField(
        max_length=16,
        choices=DataFormat.choices,
        default=DataFormat.AUTO,
        verbose_name='Veri Biçimi'
    )
    remote_host = models.CharField(max_length=255, blank=True, verbose_name='Sunucu Host')
    remote_port = models.PositiveIntegerField(default=22, verbose_name='Sunucu Portu')
    remote_path = models.CharField(max_length=255, blank=True, verbose_name='Uzak Dosya Yolu')
    remote_username = models.CharField(max_length=120, blank=True, verbose_name='Kullanıcı Adı')
    remote_password = models.CharField(max_length=255, blank=True, verbose_name='Parola')
    payload = models.JSONField(blank=True, null=True, verbose_name='Son Veri')
    payload_text = models.TextField(blank=True, verbose_name='Son Metin İçeriği')
    content_type = models.CharField(max_length=120, blank=True, verbose_name='İçerik Türü')
    download_file = models.FileField(upload_to='external_feeds/', blank=True, null=True, verbose_name='İndirilen Dosya')
    status_code = models.PositiveIntegerField(blank=True, null=True, verbose_name='HTTP Durum Kodu')
    response_time_ms = models.PositiveIntegerField(blank=True, null=True, verbose_name='Yanıt Süresi (ms)')
    fetched_at = models.DateTimeField(blank=True, null=True, verbose_name='Son Çekilme Zamanı')
    last_error = models.TextField(blank=True, verbose_name='Son Hata Mesajı')

    class Meta:
        verbose_name = 'Harici Veri Kaynağı'
        verbose_name_plural = 'Harici Veri Kaynakları'
        ordering = ['source_name']

    def __str__(self) -> str:
        return self.source_name

    def clean(self) -> None:
        errors: dict[str, str] = {}
        if self.connection_type == self.ConnectionType.HTTP:
            if not self.endpoint:
                errors['endpoint'] = 'HTTP bağlantıları için API Uç Noktası zorunludur.'
            elif not self.endpoint.lower().startswith(('http://', 'https://')):
                errors['endpoint'] = 'Geçerli bir HTTP(S) adresi giriniz.'
        elif self.connection_type == self.ConnectionType.SFTP:
            if not self.remote_host:
                errors['remote_host'] = 'SFTP bağlantıları için sunucu host gerekli.'
            if not self.remote_path:
                errors['remote_path'] = 'SFTP bağlantıları için uzak dosya yolu gerekli.'
            if not self.remote_username:
                errors['remote_username'] = 'SFTP bağlantıları için kullanıcı adı gerekli.'
        if errors:
            raise ValidationError(errors)

    def fetch(self, *, session: SupportsGet | None = None, timeout: float = 10.0) -> Any:
        start = time.perf_counter()
        if self.connection_type == self.ConnectionType.SFTP:
            try:
                response = self._fetch_sftp(timeout=timeout)
            except Exception as exc:
                self._record_failure(exc, start, response=None)
                raise
        else:
            response = self._fetch_http(session=session, timeout=timeout, start=start)

        return self._process_response(response, start)

    def _fetch_http(
        self,
        *,
        session: SupportsGet | None,
        timeout: float,
        start: float,
    ) -> Any:
        client = session or requests
        try:
            response = client.get(self.endpoint, timeout=timeout)
        except Exception as exc:
            response = getattr(exc, 'response', None)
            self._record_failure(exc, start, response=response)
            raise

        if hasattr(response, 'raise_for_status'):
            try:
                response.raise_for_status()
            except Exception as exc:
                self._record_failure(exc, start, response=response)
                raise
        return response

    def _fetch_sftp(self, *, timeout: float) -> '_SFTPResponse':
        host = self.remote_host
        port = self.remote_port or 22
        if not host or not self.remote_path:
            raise ValueError('SFTP kaynakları için host ve dosya yolu zorunludur.')

        transport = paramiko.Transport((host, port))
        transport.banner_timeout = timeout
        transport.connect(
            username=self.remote_username or None,
            password=self.remote_password or None,
        )
        sftp = paramiko.SFTPClient.from_transport(transport)
        try:
            with sftp.open(self.remote_path, 'rb') as remote_file:
                content = remote_file.read()
        finally:
            sftp.close()
            transport.close()

        return _SFTPResponse(content=content, path=self.remote_path)

    def _process_response(self, response: Any, start: float) -> Any:
        elapsed = int((time.perf_counter() - start) * 1000)
        self.response_time_ms = elapsed
        self.status_code = getattr(response, 'status_code', None) or 200
        self.fetched_at = timezone.now()
        self.content_type = getattr(response, 'headers', {}).get('Content-Type', '')

        path_hint = getattr(response, 'path_hint', None)
        resolved_format = self._resolve_format(response, path_hint=path_hint)
        content = getattr(response, 'content', b'') or b''
        processed_payload: Any = None
        payload_text = ''

        try:
            if resolved_format == self.DataFormat.JSON:
                processed_payload = response.json()
                payload_text = json.dumps(processed_payload, ensure_ascii=False, indent=2)
            elif resolved_format in {self.DataFormat.CSV, self.DataFormat.TEXT}:
                payload_text = response.text if hasattr(response, 'text') else content.decode('utf-8', errors='replace')
                if resolved_format == self.DataFormat.CSV:
                    processed_payload = self._parse_csv(payload_text)
            else:
                payload_text = ''
        except Exception as exc:
            self._record_processing_failure(exc)

        file_changed = self._store_download(content, resolved_format, path_hint)

        self.payload = processed_payload if isinstance(processed_payload, (dict, list)) else None
        self.payload_text = payload_text
        self.last_error = ''
        update_fields = [
            'status_code',
            'response_time_ms',
            'fetched_at',
            'content_type',
            'payload',
            'payload_text',
            'last_error',
        ]
        if file_changed:
            update_fields.append('download_file')
        self.save(update_fields=update_fields)

        return processed_payload if processed_payload is not None else payload_text

    def _record_failure(self, exc: Exception, start: float, *, response: Any | None) -> None:
        removed = self._clear_download_file()
        self.status_code = getattr(response, 'status_code', None)
        self.response_time_ms = int((time.perf_counter() - start) * 1000)
        self.fetched_at = timezone.now()
        self.payload = None
        self.payload_text = ''
        self.content_type = getattr(response, 'headers', {}).get('Content-Type', '') if response else ''
        self.last_error = str(exc)
        update_fields = [
            'status_code',
            'response_time_ms',
            'fetched_at',
            'payload',
            'payload_text',
            'content_type',
            'last_error',
        ]
        if removed:
            update_fields.append('download_file')
        self.save(update_fields=update_fields)

    def _record_processing_failure(self, exc: Exception) -> None:
        message = f'Veri işleme hatası: {exc}'
        self.payload = None
        self.payload_text = ''
        self.last_error = message
        self.save(update_fields=[
            'status_code',
            'response_time_ms',
            'fetched_at',
            'content_type',
            'payload',
            'payload_text',
            'last_error',
        ])
        raise ValueError(message)

    def _resolve_format(self, response: Any, *, path_hint: str | None = None) -> str:
        if self.data_format != self.DataFormat.AUTO:
            return self.data_format

        content_type = getattr(response, 'headers', {}).get('Content-Type', '') or ''
        lowered = content_type.lower()
        if 'json' in lowered:
            return self.DataFormat.JSON
        if 'csv' in lowered or 'excel' in lowered:
            return self.DataFormat.CSV
        if lowered.startswith('text/'):
            return self.DataFormat.TEXT

        hint = path_hint or urlparse(self.endpoint).path.lower()
        if hint.endswith('.json'):
            return self.DataFormat.JSON
        if hint.endswith('.csv') or hint.endswith('.tsv'):
            return self.DataFormat.CSV
        if any(hint.endswith(ext) for ext in ['.txt', '.log', '.md']):
            return self.DataFormat.TEXT
        return self.DataFormat.BINARY

    def _parse_csv(self, text: str) -> list[dict[str, Any]]:
        if not text.strip():
            return []
        reader = csv.DictReader(io.StringIO(text))
        if reader.fieldnames is None:
            return []
        return [row for row in reader]

    def _store_download(self, content: bytes, data_format: str, path_hint: str | None) -> bool:
        if content is None:
            return False

        changed = self._clear_download_file()

        if not content:
            return changed

        extension = self._determine_extension(data_format, path_hint)
        filename = self._build_filename(extension)
        self.download_file.save(filename, ContentFile(content), save=False)
        return True

    def _build_filename(self, extension: str) -> str:
        base = slugify(self.source_name) or 'external-feed'
        timestamp = timezone.now().strftime('%Y%m%d%H%M%S')
        if not extension.startswith('.'):
            extension = f'.{extension}' if extension else ''
        return f'{base}-{timestamp}{extension}'

    def _determine_extension(self, data_format: str, path_hint: str | None) -> str:
        if data_format == self.DataFormat.JSON:
            return '.json'
        if data_format == self.DataFormat.CSV:
            return '.csv'
        if data_format == self.DataFormat.TEXT:
            return '.txt'
        content_type = self.content_type.split(';')[0] if self.content_type else ''
        guessed = mimetypes.guess_extension(content_type) if content_type else ''
        if guessed:
            return guessed
        if path_hint:
            path = Path(path_hint)
        else:
            path = Path(urlparse(self.endpoint).path)
        if path.suffix:
            return path.suffix
        return '.bin'

    def _clear_download_file(self) -> bool:
        if self.download_file:
            self.download_file.delete(save=False)
            self.download_file = None
            return True
        return False


class _SFTPResponse:
    def __init__(self, *, content: bytes, path: str) -> None:
        self.content = content or b''
        self.path_hint = path
        self.status_code = 200
        content_type, _ = mimetypes.guess_type(path)
        self.headers = {'Content-Type': content_type or ''}

    def raise_for_status(self) -> None:  # pragma: no cover - compatibility shim
        return None

    @property
    def text(self) -> str:
        return self.content.decode('utf-8', errors='replace')

    def json(self) -> Any:
        return json.loads(self.text)
