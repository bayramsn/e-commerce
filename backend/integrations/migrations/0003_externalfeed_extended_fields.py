from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('integrations', '0002_default_feed'),
    ]

    operations = [
        migrations.AddField(
            model_name='externalfeed',
            name='content_type',
            field=models.CharField(blank=True, max_length=120, verbose_name='İçerik Türü'),
        ),
        migrations.AddField(
            model_name='externalfeed',
            name='data_format',
            field=models.CharField(choices=[('auto', 'Otomatik algıla'), ('json', 'JSON'), ('csv', 'CSV'), ('text', 'Düz metin'), ('binary', 'Dosya')], default='auto', max_length=16, verbose_name='Veri Biçimi'),
            preserve_default=False,
        ),
        migrations.AddField(
            model_name='externalfeed',
            name='download_file',
            field=models.FileField(blank=True, null=True, upload_to='external_feeds/', verbose_name='İndirilen Dosya'),
        ),
        migrations.AddField(
            model_name='externalfeed',
            name='payload_text',
            field=models.TextField(blank=True, verbose_name='Son Metin İçeriği'),
        ),
    ]
