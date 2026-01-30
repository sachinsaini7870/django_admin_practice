from django.contrib import admin
from . import models


class BlogAdminArea(admin.AdminSite):
    site_header = "Blog Admin"
    site_title = "Blog Admin Portal"


class TestAdminPermissions(admin.ModelAdmin):
    '''
    Docstring for TestAdminPermissions
    
    If user from 'editors' group has only view permisions
    except all user have all permissions.
    '''

    def has_delete_permission(self, request, obj=...):

        if request.user.groups.filter(name="editors").exists():
            return False

        return obj

    def has_add_permission(self, request):
        if request.user.groups.filter(name="editors").exists():
            return False

        return True

    def has_change_permission(self, request, obj=...):
        if request.user.groups.filter(name="editors").exists():
            return False

        return obj

    def has_view_permission(self, request, obj=...):
        return True


blog_site = BlogAdminArea(name="BlogAdmin")

blog_site.register(models.Post, TestAdminPermissions)
admin.site.register(models.Post, TestAdminPermissions)
