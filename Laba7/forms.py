from django import forms
from .models import Movie


# Форма на основе forms.Form: все поля и проверки описаны вручную
class MovieSimpleForm(forms.Form):
    title = forms.CharField(
        label='Название', min_length=2, max_length=100,
        widget=forms.TextInput(attrs={'placeholder': 'Название фильма'}),
        help_text='От 2 до 100 символов')
    director = forms.CharField(
        label='Режиссер', min_length=3, max_length=50,
        widget=forms.TextInput(attrs={'placeholder': 'Имя режиссера'}),
        help_text='От 3 до 50 символов')
    year = forms.IntegerField(
        label='Год выпуска', min_value=1900, max_value=2025, initial=2025,
        help_text='От 1900 до 2025')
    genre = forms.ChoiceField(
        label='Жанр', choices=[('', 'Выберите жанр')] + Movie.GENRES)
    duration = forms.IntegerField(
        label='Продолжительность (мин)', min_value=1, max_value=500, initial=90,
        help_text='От 1 до 500 минут')
    rating = forms.FloatField(
        label='Рейтинг', required=False, min_value=0, max_value=10,
        widget=forms.NumberInput(attrs={'step': '0.1'}),
        help_text='От 0 до 10, необязательно')
    description = forms.CharField(
        label='Описание', required=False, max_length=1000,
        widget=forms.Textarea(attrs={'rows': 5}),
        help_text='До 1000 символов, необязательно')
    language = forms.CharField(
        label='Язык', required=False, min_length=2, max_length=50, initial='Русский',
        help_text='От 2 до 50 символов, необязательно')


# Форма на основе модели: поля и проверки берутся из Movie
class MovieForm(forms.ModelForm):
    class Meta:
        model = Movie
        fields = '__all__'
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Название фильма'}),
            'director': forms.TextInput(attrs={'placeholder': 'Имя режиссера'}),
            'rating': forms.NumberInput(attrs={'step': '0.1'}),
            'description': forms.Textarea(attrs={'rows': 5}),
        }
        help_texts = {
            'year': 'От 1900 до 2025',
            'duration': 'От 1 до 500 минут',
            'rating': 'От 0 до 10, необязательно',
        }
