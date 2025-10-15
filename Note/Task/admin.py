from django.contrib import admin
from Task.models import *
 # Register your models here.

@admin.register(Note_details)
class NoteAdmin(admin.ModelAdmin):
    list_display = ['Note_title','Note_description']