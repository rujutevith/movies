from django.contrib import admin
from .models import Movie

@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ('name', 'movie_type', 'translator_name', 'created_at')
    list_filter = ('movie_type', 'created_at')
    search_fields = ('name', 'translator_name')
    fieldsets = (
        ('Movie Information', {
            'fields': ('name', 'movie_type', 'translator_name')
        }),
        ('Media', {
            'fields': ('image', 'video_link')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    readonly_fields = ('created_at', 'updated_at')
