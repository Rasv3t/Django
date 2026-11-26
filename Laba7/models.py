from django.core.validators import (MaxLengthValidator, MaxValueValidator,
                                    MinLengthValidator, MinValueValidator)
from django.db import models


class Movie(models.Model):

    GENRES = [
        ('action', 'Боевик'),
        ('comedy', 'Комедия'),
        ('drama', 'Драма'),
        ('horror', 'Ужасы'),
        ('fantasy', 'Фантастика'),
    ]

    title = models.CharField('Название', max_length=100,
                             validators=[MinLengthValidator(2)])
    director = models.CharField('Режиссер', max_length=50,
                                validators=[MinLengthValidator(3)])
    year = models.IntegerField('Год выпуска',
                               validators=[MinValueValidator(1900), MaxValueValidator(2025)])
    genre = models.CharField('Жанр', max_length=20, choices=GENRES)
    duration = models.IntegerField('Продолжительность (мин)',
                                   validators=[MinValueValidator(1), MaxValueValidator(500)])
    rating = models.FloatField('Рейтинг', blank=True, null=True,
                               validators=[MinValueValidator(0), MaxValueValidator(10)])
    description = models.TextField('Описание', max_length=1000, blank=True,
                                   validators=[MaxLengthValidator(1000)])
    language = models.CharField('Язык', max_length=50, blank=True,
                                validators=[MinLengthValidator(2)])

    def __str__(self):
        return f'{self.title} ({self.year})'
