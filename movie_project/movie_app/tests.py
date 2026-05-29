from django.test import TestCase
from .models import Movie

class MovieModelTest(TestCase):
    def setUp(self):
        Movie.objects.create(
            name='Test Movie',
            video_link='https://www.youtube.com/watch?v=test',
            movie_type='action',
            translator_name='Test Translator'
        )
    
    def test_movie_creation(self):
        movie = Movie.objects.get(name='Test Movie')
        self.assertEqual(movie.translator_name, 'Test Translator')
