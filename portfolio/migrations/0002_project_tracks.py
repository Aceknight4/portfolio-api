from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('portfolio', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='project',
            name='tracks',
            field=models.JSONField(
                blank=True, default=list,
                help_text='Any of: security, fullstack, automation. Leave empty to let the site guess.'),
        ),
    ]
