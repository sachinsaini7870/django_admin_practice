from django.contrib import admin
# from blog.models import Post, Category
import django.apps

# admin.site.register(Post)
# admin.site.register(Category)


# @admin.register(Post)
# class PostAdmin(admin.ModelAdmin):
#     fields = ["title", "author"]  # for showing specific fields


# admin.site.register(Post, PostAdmin)

models = django.apps.apps.get_models()
print(models)

for model in models:    # Register all model using loop
    try:
        admin.site.register(model)
    except admin.sites.AlreadyRegistered:
        pass
    
admin.site.unregister(django.contrib.sessions.models.Session) # unregiter session model