from django.db import models

class Movie(models.Model):
    TYPE_CHOICES = [
        ('action', 'Action'),
        ('comedy', 'Comedy'),
        ('drama', 'Drama'),
        ('horror', 'Horror'),
        ('thriller', 'Thriller'),
        ('romance', 'Romance'),
        ('sci-fi', 'Science Fiction'),
        ('animation', 'Animation'),
        ('documentary', 'Documentary'),
    ]
    
    name = models.CharField(max_length=255, unique=True)
    image = models.ImageField(upload_to='movies/', null=True, blank=True)
    video_link = models.URLField()
    movie_type = models.CharField(max_length=50, choices=TYPE_CHOICES)
    translator_name = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = 'Movies'
    
    def __str__(self):
        return self.name
