from django.urls import path
from . import views

urlpatterns = [
    path('', views.create_movie, name='create_movie'),
    path('unrelated/', views.unrelated_form, name='unrelated_form'),
    path('related-manual/', views.manual_form, name='manual_create'),
    path('related-manual/<int:movie_id>/', views.manual_form, name='manual_edit'),
    path('edit/<int:movie_id>/', views.edit_movie, name='edit_movie'),
    path('delete/<int:movie_id>/', views.delete_movie, name='delete_movie'),
]
