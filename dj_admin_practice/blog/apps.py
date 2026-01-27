from django.apps import AppConfig
from django.contrib.admin import apps as admin_apps


class BlogConfig(AppConfig):
    name = 'blog'



class BlogAdminConfig(admin_apps.AdminConfig):
    default = False
    default_site = 'blog.admin.BlogAdminArea'