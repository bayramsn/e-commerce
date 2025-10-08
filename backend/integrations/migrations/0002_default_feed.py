from django.db import migrations


def create_default_feed(apps, schema_editor):
    ExternalFeed = apps.get_model('integrations', 'ExternalFeed')
    if not ExternalFeed.objects.filter(source_name='JsonPlaceholder Todo').exists():
        ExternalFeed.objects.create(
            source_name='JsonPlaceholder Todo',
            endpoint='https://jsonplaceholder.typicode.com/todos/1',
        )


def remove_default_feed(apps, schema_editor):
    ExternalFeed = apps.get_model('integrations', 'ExternalFeed')
    ExternalFeed.objects.filter(source_name='JsonPlaceholder Todo').delete()


class Migration(migrations.Migration):

    dependencies = [
        ('integrations', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(create_default_feed, remove_default_feed),
    ]
