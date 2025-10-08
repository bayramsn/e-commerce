from __future__ import annotations

from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import MagicMock, Mock, patch

from django.test import TestCase, override_settings

from integrations.models import ExternalFeed


class ExternalFeedFetchTests(TestCase):
    def setUp(self) -> None:
        super().setUp()
        self.tmp_dir = TemporaryDirectory()
        self.addCleanup(self.tmp_dir.cleanup)

    def test_fetch_success(self) -> None:
        with override_settings(MEDIA_ROOT=self.tmp_dir.name):
            feed = ExternalFeed.objects.create(
                source_name='Test Kaynağı',
                endpoint='https://example.com/api/data',
            )

            dummy_response = Mock()
            dummy_response.status_code = 200
            dummy_response.headers = {'Content-Type': 'application/json'}
            dummy_response.raise_for_status.return_value = None
            dummy_response.json.return_value = {'value': 42}
            dummy_response.content = b'{"value": 42}'

            dummy_session = Mock()
            dummy_session.get.return_value = dummy_response

            data = feed.fetch(session=dummy_session)

            feed.refresh_from_db()
            self.assertEqual(data, {'value': 42})
            self.assertEqual(feed.payload, {'value': 42})
            self.assertTrue(feed.payload_text.strip().startswith('{'))
            self.assertEqual(feed.status_code, 200)
            self.assertEqual(feed.last_error, '')
            self.assertIsNotNone(feed.fetched_at)
            self.assertIsNotNone(feed.download_file)
            self.assertTrue(feed.download_file.name.endswith('.json'))
            self.assertTrue(Path(feed.download_file.path).exists())
            dummy_session.get.assert_called_once_with('https://example.com/api/data', timeout=10.0)

    def test_fetch_csv_auto_detection(self) -> None:
        csv_body = 'id,name\n1,Alpha\n2,Beta\n'
        with override_settings(MEDIA_ROOT=self.tmp_dir.name):
            feed = ExternalFeed.objects.create(
                source_name='CSV Kaynağı',
                endpoint='https://example.com/export.csv',
            )

            dummy_response = Mock()
            dummy_response.status_code = 200
            dummy_response.headers = {'Content-Type': 'text/csv'}
            dummy_response.raise_for_status.return_value = None
            dummy_response.text = csv_body
            dummy_response.content = csv_body.encode('utf-8')

            dummy_session = Mock()
            dummy_session.get.return_value = dummy_response

            data = feed.fetch(session=dummy_session)

            feed.refresh_from_db()
            self.assertEqual(feed.content_type, 'text/csv')
            self.assertEqual(data, [{'id': '1', 'name': 'Alpha'}, {'id': '2', 'name': 'Beta'}])
            self.assertEqual(feed.payload, [{'id': '1', 'name': 'Alpha'}, {'id': '2', 'name': 'Beta'}])
            self.assertIn('Alpha', feed.payload_text)
            self.assertTrue(feed.download_file.name.endswith('.csv'))
            self.assertTrue(Path(feed.download_file.path).exists())

    def test_fetch_failure(self) -> None:
        feed = ExternalFeed.objects.create(
            source_name='Hatalı Kaynak',
            endpoint='https://example.com/api/error',
        )

        dummy_session = Mock()
        dummy_session.get.side_effect = Exception('Bağlantı hatası')

        with self.assertRaises(Exception):
            feed.fetch(session=dummy_session)

        feed.refresh_from_db()
        self.assertIsNone(feed.payload)
        self.assertEqual(feed.payload_text, '')
        self.assertEqual(feed.last_error, 'Bağlantı hatası')
        self.assertIsNone(feed.status_code)
        self.assertIsNotNone(feed.fetched_at)
        self.assertFalse(feed.download_file)

    def test_fetch_sftp_json(self) -> None:
        with override_settings(MEDIA_ROOT=self.tmp_dir.name):
            feed = ExternalFeed.objects.create(
                source_name='SFTP Kaynağı',
                connection_type=ExternalFeed.ConnectionType.SFTP,
                remote_host='sftp.example.com',
                remote_path='/exports/sample.json',
                remote_username='deploy',
                remote_password='secret',
            )

            with patch('integrations.models.paramiko.Transport') as mock_transport_cls, \
                    patch('integrations.models.paramiko.SFTPClient') as mock_sftp_cls:
                mock_transport = Mock()
                mock_transport_cls.return_value = mock_transport

                mock_sftp = Mock()
                mock_sftp_cls.from_transport.return_value = mock_sftp

                remote_file = Mock()
                remote_file.read.return_value = b'{"items": [1, 2, 3]}'

                open_cm = MagicMock()
                open_cm.__enter__.return_value = remote_file
                open_cm.__exit__.return_value = False
                mock_sftp.open.return_value = open_cm

                data = feed.fetch(timeout=5.0)

                feed.refresh_from_db()
                self.assertEqual(data, {'items': [1, 2, 3]})
                self.assertEqual(feed.payload, {'items': [1, 2, 3]})
                self.assertIn('items', feed.payload_text)
                self.assertEqual(feed.status_code, 200)
                self.assertEqual(feed.content_type, 'application/json')
                self.assertTrue(feed.download_file.name.endswith('.json'))
                self.assertTrue(Path(feed.download_file.path).exists())

                mock_transport_cls.assert_called_once_with(('sftp.example.com', 22))
                mock_transport.connect.assert_called_once_with(
                    username='deploy',
                    password='secret',
                )
                mock_sftp_cls.from_transport.assert_called_once_with(mock_transport)
                mock_sftp.open.assert_called_once_with('/exports/sample.json', 'rb')
                mock_sftp.close.assert_called_once()
                mock_transport.close.assert_called_once()
