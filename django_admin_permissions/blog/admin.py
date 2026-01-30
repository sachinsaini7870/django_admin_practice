from django.contrib import admin
from . import models


class BlogAdminArea(admin.AdminSite):
    site_header = "Blog Admin"
    site_title = "Blog Admin Portal"


class TestAdminPermissions(admin.ModelAdmin):

    def has_delete_permission(self, request, obj=...):
        return obj is ... or obj.pk != 2

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=...):
        return False

    def has_view_permission(self, request, obj=...):
        return True


blog_site = BlogAdminArea(name="BlogAdmin")

blog_site.register(models.Post, TestAdminPermissions)
