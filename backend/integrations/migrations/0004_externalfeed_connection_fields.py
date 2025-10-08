from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('integrations', '0003_externalfeed_extended_fields'),
    ]

    operations = [
        migrations.AddField(
            model_name='externalfeed',
            name='connection_type',
            field=models.CharField(choices=[('http', 'HTTP(S)'), ('sftp', 'SFTP')], default='http', max_length=16, verbose_name='Bağlantı Tipi'),
        ),
        migrations.AddField(
            model_name='externalfeed',
            name='remote_host',
            field=models.CharField(blank=True, max_length=255, verbose_name='Sunucu Host'),
        ),
        migrations.AddField(
            model_name='externalfeed',
            name='remote_password',
            field=models.CharField(blank=True, max_length=255, verbose_name='Parola'),
        ),
        migrations.AddField(
            model_name='externalfeed',
            name='remote_path',
            field=models.CharField(blank=True, max_length=255, verbose_name='Uzak Dosya Yolu'),
        ),
        migrations.AddField(
            model_name='externalfeed',
            name='remote_port',
            field=models.PositiveIntegerField(default=22, verbose_name='Sunucu Portu'),
        ),
        migrations.AddField(
            model_name='externalfeed',
            name='remote_username',
            field=models.CharField(blank=True, max_length=120, verbose_name='Kullanıcı Adı'),
        ),
        migrations.AlterField(
            model_name='externalfeed',
            name='endpoint',
            field=models.URLField(blank=True, verbose_name='API Uç Noktası'),
        ),
    ]
