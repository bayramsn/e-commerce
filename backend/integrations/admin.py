from __future__ import annotations

import json
from typing import Any

from django import forms
from django.contrib import admin, messages
from django.http import HttpRequest
from django.utils.html import format_html

from .models import ExternalFeed


@admin.register(ExternalFeed)
class ExternalFeedAdmin(admin.ModelAdmin):
    list_display = (
        'source_name',
        'connection_type',
        'target_display',
        'data_format',
        'content_type',
        'status_code',
        'fetched_at',
        'response_time_ms',
        'download_available',
        'short_error',
    )
    readonly_fields = (
        'content_type',
        'status_code',
        'response_time_ms',
        'fetched_at',
        'last_error',
        'download_link',
        'payload_preview',
    )
    fieldsets = (
        (
            'Kaynak Bilgisi',
            {
                'fields': (
                    'source_name',
                    'connection_type',
                    'data_format',
                )
            },
        ),
        (
            'HTTP Ayarları',
            {
                'fields': ('endpoint',),
                'classes': ('collapse',),
            },
        ),
        (
            'SFTP Ayarları',
            {
                'fields': (
                    'remote_host',
                    'remote_port',
                    'remote_path',
                    'remote_username',
                    'remote_password',
                ),
                'classes': ('collapse',),
            },
        ),
        (
            'Son Durum',
            {
                'fields': (
                    'content_type',
                    'status_code',
                    'response_time_ms',
                    'fetched_at',
                    'last_error',
                    'download_link',
                    'payload_preview',
                )
            },
        ),
    )
    actions = ['fetch_from_source']
    search_fields = ('source_name', 'endpoint', 'remote_host', 'remote_path')
    list_filter = ('connection_type', 'data_format', 'status_code')

    def fetch_from_source(self, request: HttpRequest, queryset: Any) -> None:
        successes = 0
        failures = 0
        for feed in queryset:
            try:
                feed.fetch()
            except Exception as exc:  # pragma: no cover - we only display message
                failures += 1
                messages.error(
                    request,
                    f"{feed.source_name} kaynağı alınamadı: {exc}",
                )
            else:
                successes += 1
        if successes:
            messages.success(request, f"{successes} kaynak başarıyla yenilendi.")
        if failures and not successes:
            messages.warning(request, "Hiçbir kaynak başarıyla yenilenemedi.")

    fetch_from_source.short_description = 'Seçili kaynakları dış sunucudan güncelle'

    def target_display(self, obj: ExternalFeed) -> str:
        if obj.connection_type == obj.ConnectionType.HTTP:
            return obj.endpoint or '—'
        host = obj.remote_host or '—'
        if host == '—':
            return '—'
        path = obj.remote_path or ''
        return f"{host}:{obj.remote_port}{path}"

    target_display.short_description = 'Hedef'

    def short_error(self, obj: ExternalFeed) -> str:
        if not obj.last_error:
            return '—'
        return (obj.last_error[:60] + '…') if len(obj.last_error) > 60 else obj.last_error

    short_error.short_description = 'Son Hata'

    def download_available(self, obj: ExternalFeed) -> bool:
        return bool(obj.download_file)

    download_available.boolean = True
    download_available.short_description = 'Dosya'

    def download_link(self, obj: ExternalFeed) -> str:
        if obj.download_file:
            return format_html(
                "<a href='{}' download target='_blank'>Dosyayı indir</a>",
                obj.download_file.url,
            )
        return '—'

    download_link.short_description = 'İndir'

    def payload_preview(self, obj: ExternalFeed) -> str:
        if obj.payload:
            formatted = json.dumps(obj.payload, indent=2, ensure_ascii=False)
            return format_html("<pre style='white-space: pre-wrap;'>{}</pre>", formatted)
        if obj.payload_text:
            return format_html("<pre style='white-space: pre-wrap;'>{}</pre>", obj.payload_text)
        if obj.download_file:
            return 'Veri dosya olarak indirilebilir.'
        return 'Henüz veri bulunmuyor.'

    payload_preview.short_description = 'Veri Önizlemesi'

    def formfield_for_dbfield(self, db_field, request, **kwargs):  # type: ignore[override]
        if db_field.name == 'remote_password':
            kwargs.setdefault('widget', forms.PasswordInput(render_value=True))
        return super().formfield_for_dbfield(db_field, request, **kwargs)
