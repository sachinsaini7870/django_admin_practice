from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User


class Category(models.Model):
    name = models.CharField(max_length=100)

    class Meta:
        verbose_name = "Category"
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name


class Post(models.Model):
    title = models.CharField(max_length=250, help_text="This is the title")
    content = models.TextField(default=None, blank=True)

    class Meta:
        verbose_name = "Post"
        verbose_name_plural = "Posts"
        # ordering = ('-publish')

    def __str__(self):
        return self.title
