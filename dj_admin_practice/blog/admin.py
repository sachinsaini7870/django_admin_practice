from django.contrib import admin
from blog.models import Post, Category


# admin.site.register(Post)
# admin.site.register(Category)

TEXT = 'Some text that we can include'

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    # fields = ["title", ("author", "slug")]  # for showing specific fields
    fieldsets = [
        (
            "Section 1",
            {
                "fields": (
                    "title",
                    "author",
                ),
                'description': '%s' % TEXT,
            },
        ),
        (
            "Section 2",
            {
                "fields": (
                    'slug',
                ),
                'classes': ('wide',),

            },
        ),
    ]


# admin.site.register(Post, PostAdmin)
