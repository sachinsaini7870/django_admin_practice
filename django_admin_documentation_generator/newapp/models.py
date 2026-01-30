from django.db import models


class Post(models.Model):
    title = models.CharField(max_length=250, help_text="This is the title")
    content = models.TextField(default=None, blank=True)

    class Meta:
        verbose_name = "Post"
        verbose_name_plural = "Posts"

    def __str__(self):
        return self.title
