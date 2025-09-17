from django.contrib import admin
from .models import Post

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    fieldsets = (
        ("General Info", {
            "classes": ("grp-collapse grp-open", "grp-tab grp-tab-general"),
            "fields": ("title", "content"),
        }),
        ("Publication", {
            "classes": ("grp-collapse grp-open", "grp-tab grp-tab-publication"),
            "fields": ("data_posted", "authors"),
        }),
        ("SEO", {
            "classes": ("grp-collapse grp-open", "grp-tab grp-tab-seo"),
            "fields": (),
        }),
    )
    autocomplete_fields = ["authors"]

    # 👇 This defines the actual tab order
    grappelli_tabs = [
        ("general", "General Info"),
        ("publication", "Publication"),
        ("seo", "SEO"),
    ]
