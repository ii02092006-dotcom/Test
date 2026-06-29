from django.contrib import admin
from .models import Folder, Note

@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    list_display = ['title', 'owner', 'folder', 'created_at', 'updated_at']
    list_filter = ['owner', 'folder', 'created_at']
    search_fields = ['title', 'content']

@admin.register(Folder)
class FolderAdmin(admin.ModelAdmin):
    list_display = ['name', 'parent', 'owner', 'created_at']
    list_filter = ['owner', 'created_at']
    search_fields = ['name']


# Register your models here.
