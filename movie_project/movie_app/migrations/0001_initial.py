# Generated migration for initial Movie model setup

from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='Movie',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=255, unique=True)),
                ('image', models.ImageField(blank=True, null=True, upload_to='movies/')),
                ('video_link', models.URLField()),
                ('movie_type', models.CharField(
                    choices=[
                        ('action', 'Action'),
                        ('comedy', 'Comedy'),
                        ('drama', 'Drama'),
                        ('horror', 'Horror'),
                        ('thriller', 'Thriller'),
                        ('romance', 'Romance'),
                        ('sci-fi', 'Science Fiction'),
                        ('animation', 'Animation'),
                        ('documentary', 'Documentary'),
                    ],
                    max_length=50
                )),
                ('translator_name', models.CharField(max_length=255)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
            ],
            options={
                'verbose_name_plural': 'Movies',
                'ordering': ['-created_at'],
            },
        ),
    ]
