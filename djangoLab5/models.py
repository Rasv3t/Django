from django.db import models

class Category(models.Model):

    name = models.CharField(max_length=16)

    def __str__(self):
        return self.name

class Product(models.Model):

    name = models.CharField(max_length=32)
    description = models.TextField()
    price = models.IntegerField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE)

# class Author(models.Model):
#
#     name = models.CharField(max_length=100)
#     birthday = models.DateField()

# class Book(models.Model):
#
#     title = models.CharField(max_length=100)
#     author = models.ForeignKey(Author, on_delete=models.CASCADE)
#     publicate_date = models.DateField()

class Department(models.Model):

    department_id = models.IntegerField(primary_key=True)
    name = models.CharField(max_length=200)

class Course(models.Model):

    course_id = models.IntegerField(primary_key=True)
    departments = models.ForeignKey(Department, default=1, on_delete=models.CASCADE)
    name = models.CharField(max_length=50)

class Student(models.Model):

    student_id = models.IntegerField(primary_key=True)
    first_name = models.CharField(max_length=200)
    last_name = models.CharField(max_length=200)
    course = models.ManyToManyField(Course)
    date_of_birth = models.DateField()

class Genre(models.Model):

    name = models.CharField(max_length=200, help_text='Введите жанр книги')

class Author2(models.Model):

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    date_of_birth = models.DateField(blank=True, null=True)
    date_of_death = models.DateField(blank=True, null=True)

    class Meta:
        ordering = ['last_name']

class Book2(models.Model):

    title = models.CharField(max_length=200)
    summary = models.CharField(max_length=255, help_text='Введите описание книги')
    isbn = models.CharField(max_length=13, help_text='Введите код ISBN')
    genre = models.ManyToManyField(Genre, help_text='Введите жанр книги')
    author = models.ManyToManyField(Author2, blank=True, null=True)