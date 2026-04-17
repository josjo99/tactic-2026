from django.contrib import admin
from api.models import Project, File, Standard

# Register your models here.
@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display=['name', 'id','conversation_id', 'standard_id']

@admin.register(File)
class FileAdmin(admin.ModelAdmin):
    list_display=['id', 'file', 'file_type', 'project', 'is_deleted']

@admin.register(Standard)
class StandardAdmin(admin.ModelAdmin):
    list_display=['id', 'name', 'document']