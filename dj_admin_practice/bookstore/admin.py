from django.contrib import admin
from .models import Profile
from django.contrib.admin import SimpleListFilter as simpleListFilter


class EmailFilter(simpleListFilter):

    title = "Email Filter"
    parameter_name = "user__email"

    def lookups(self, request, model_admin):
        return (("has_email", "Has Email"), ("no_email", "No Email"))

    def queryset(self, request, queryset):
        if not self.value():
            return queryset
        if self.value().lower() == "has_email":
            return queryset.exclude(user__email="")
        if self.value().lower() == "no_email":
            return queryset.filter(user__email="")


class Filter(admin.ModelAdmin):
    list_display = ("id", "email", "created_at", "role", "is_active")
    list_filter = ("is_active", "role", "created_at", EmailFilter)


admin.site.register(Profile, Filter)

