from django.db import models
from django.contrib.auth.models import User

# Surchage du model User pour ajouter une image de profil et une bio
class Profil(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    image = models.ImageField(upload_to="profile_pics", default="default.jpg")
    bio = models.TextField(max_length=500, blank=True)

# Creation d'un model pour les categories et les entrées du blog
class Category(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(max_length=500, blank=True)

    def __str__(self):
        return self.name

# Creation d'un model pour les entrées du blog
class Entry(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField(max_length=2000)
    image = models.ImageField(upload_to="entry_images", blank=True, null=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
