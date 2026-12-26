from django.contrib import admin
from webapp.models import File

@admin.register(File)
class FileAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'file')
    # list_filter = ('author',)
    search_fields = ('title',)
    fields = ('id', 'title', 'file', 'created_at', 'updated_at')
    readonly_fields = ('id', 'created_at', 'updated_at')
