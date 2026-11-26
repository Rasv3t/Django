from django.forms.models import model_to_dict
from django.shortcuts import get_object_or_404, redirect, render

from .forms import MovieForm, MovieSimpleForm
from .models import Movie


# 1. Несвязанная форма: проверяем данные и показываем их, в БД не сохраняем
def unrelated_form(request):
    if request.method == 'POST':
        form = MovieSimpleForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            values = []
            for name, field in form.fields.items():
                value = data[name]
                if name == 'genre':
                    value = dict(Movie.GENRES)[value]
                if value is None or value == '':
                    value = '—'
                values.append((field.label, value))
            return render(request, 'laba7/result.html', {'values': values})
    else:
        form = MovieSimpleForm()
    return render(request, 'laba7/index.html', {'form': form})


# 2. Ручное связывание forms.Form с моделью: создание и редактирование
def manual_form(request, movie_id=None):
    movie = get_object_or_404(Movie, pk=movie_id) if movie_id else None

    if request.method == 'POST':
        form = MovieSimpleForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            if movie is None:
                movie = Movie()
            movie.title = data['title']
            movie.director = data['director']
            movie.year = data['year']
            movie.genre = data['genre']
            movie.duration = data['duration']
            movie.rating = data['rating']
            movie.description = data['description']
            movie.language = data['language']
            movie.save()
            return redirect('create_movie')
    elif movie:
        form = MovieSimpleForm(initial=model_to_dict(movie))
    else:
        form = MovieSimpleForm()

    return render(request, 'laba7/manual.html', {'form': form, 'movie': movie})


# 3. CRUD через ModelForm
# Create + Read
def create_movie(request):
    if request.method == 'POST':
        form = MovieForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('create_movie')
    else:
        form = MovieForm()
    movies = Movie.objects.all()
    return render(request, 'laba7/create.html', {'form': form, 'movies': movies})


# Update
def edit_movie(request, movie_id):
    movie = get_object_or_404(Movie, pk=movie_id)
    # копия названия для заголовка: is_valid() меняет объект формы
    old_title = movie.title
    if request.method == 'POST':
        form = MovieForm(request.POST, instance=movie)
        if form.is_valid():
            form.save()
            return redirect('create_movie')
    else:
        form = MovieForm(instance=movie)
    return render(request, 'laba7/edit.html', {'form': form, 'old_title': old_title})


# Delete
def delete_movie(request, movie_id):
    movie = get_object_or_404(Movie, pk=movie_id)
    if request.method == 'POST':
        movie.delete()
        return redirect('create_movie')
    return render(request, 'laba7/delete.html', {'movie': movie})
