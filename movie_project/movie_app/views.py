from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from django.contrib import messages
from .models import Movie
from .forms import MovieForm

def movie_list(request):
    """Display movies with pagination (2 per page initially)"""
    all_movies = Movie.objects.all()
    paginator = Paginator(all_movies, 2)  # Show 2 movies per page
    page_number = request.GET.get('page')
    movies = paginator.get_page(page_number)
    
    context = {
        'movies': movies,
        'paginator': paginator,
        'total_movies': paginator.count,
    }
    return render(request, 'movie_app/movie_list.html', context)

def movie_detail(request, pk):
    """Display single movie details"""
    movie = get_object_or_404(Movie, pk=pk)
    return render(request, 'movie_app/movie_detail.html', {'movie': movie})

def movie_create(request):
    """Create a new movie"""
    if request.method == 'POST':
        form = MovieForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Movie created successfully!')
            return redirect('movie_list')
    else:
        form = MovieForm()
    
    return render(request, 'movie_app/movie_form.html', {'form': form, 'title': 'Add New Movie'})

def movie_update(request, pk):
    """Update an existing movie"""
    movie = get_object_or_404(Movie, pk=pk)
    if request.method == 'POST':
        form = MovieForm(request.POST, request.FILES, instance=movie)
        if form.is_valid():
            form.save()
            messages.success(request, 'Movie updated successfully!')
            return redirect('movie_detail', pk=movie.pk)
    else:
        form = MovieForm(instance=movie)
    
    return render(request, 'movie_app/movie_form.html', {'form': form, 'title': 'Edit Movie', 'movie': movie})

def movie_delete(request, pk):
    """Delete a movie"""
    movie = get_object_or_404(Movie, pk=pk)
    if request.method == 'POST':
        movie.delete()
        messages.success(request, 'Movie deleted successfully!')
        return redirect('movie_list')
    
    return render(request, 'movie_app/movie_confirm_delete.html', {'movie': movie})

def search_movies(request):
    """Search movies by name or type"""
    query = request.GET.get('q', '')
    if query:
        movies = Movie.objects.filter(
            name__icontains=query
        ) | Movie.objects.filter(
            movie_type__icontains=query
        )
    else:
        movies = Movie.objects.all()
    
    paginator = Paginator(movies, 2)
    page_number = request.GET.get('page')
    movies = paginator.get_page(page_number)
    
    context = {
        'movies': movies,
        'query': query,
        'paginator': paginator,
        'total_movies': paginator.count,
    }
    return render(request, 'movie_app/search_results.html', context)
