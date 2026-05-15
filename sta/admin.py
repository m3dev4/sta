from django.contrib import admin
from .models import Entry, Category

class EntryAdmin(admin.ModelAdmin):
    list_display = ("title", "author_id", "created_at")
    list_filter = ("created_at", "category_id")
    search_fields = ("title", "content")

admin.site.register(Entry, EntryAdmin)
admin.site.register(Category)

