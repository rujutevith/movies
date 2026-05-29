from django import forms
from .models import Movie

class MovieForm(forms.ModelForm):
    class Meta:
        model = Movie
        fields = ['name', 'image', 'video_link', 'movie_type', 'translator_name']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter movie name'
            }),
            'image': forms.FileInput(attrs={
                'class': 'form-control',
                'accept': 'image/*'
            }),
            'video_link': forms.URLInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter video URL (e.g., https://youtube.com/...'
            }),
            'movie_type': forms.Select(attrs={
                'class': 'form-control'
            }),
            'translator_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter translator name'
            }),
        }
