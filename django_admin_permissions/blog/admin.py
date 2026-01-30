from django.contrib import admin
from . import models


class BlogAdminArea(admin.AdminSite):
    site_header = "Blog Admin"
    site_title = "Blog Admin Portal"


blog_site = BlogAdminArea(name="BlogAdmin")

blog_site.register(models.Post)
