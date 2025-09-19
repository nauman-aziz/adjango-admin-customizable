from django.contrib import admin
from .models import Post

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'get_authors', 'data_posted')
    list_filter = ("title",'data_posted', 'authors')
    search_fields = ('title', 'content', 'authors__username')
    date_hierarchy = 'data_posted'
    
    def get_authors(self, obj):
        return ", ".join([author.username for author in obj.authors.all()])
    get_authors.short_description = 'Authors'
    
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
