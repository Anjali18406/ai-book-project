from django.db import models

# Create your models here.

image = models.URLField(blank=True, null=True)

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    rating = models.FloatField(null=True, blank=True)
    image = models.URLField(blank=True,null=True)
    
    def __str__(self):
        return self.title