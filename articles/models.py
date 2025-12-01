from django.db import models
from django.contrib.auth.models import User


# class Author(models.Model):
#     firstname = models.CharField(max_length=100)
#     lastname = models.CharField(max_length=100)
#     username = models.CharField(max_length=70)
#     email = models.EmailField() 
#     password = models.CharField(max_length=50)
#     email = models.EmailField()

#     def __str__(self):
#         return self.firstname
    
class Category(models.Model):
    name = models.CharField(max_length=50)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name

class Article(models.Model):
    title = models.CharField(max_length=250)
    desc = models.TextField()
    image = models.ImageField(upload_to='images')
    author = models.ForeignKey(User,on_delete=models.CASCADE, related_name="article")
    category = models.ForeignKey("Category", on_delete=models.CASCADE, related_name="article")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
