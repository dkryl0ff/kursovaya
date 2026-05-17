from django.contrib import admin
from .models import Statement

@admin.register(Statement)
class StatementAdmin(admin.ModelAdmin):
    list_display = ['fullname', 'group', 'direction', 'work_type', 'supervisor_fullname', 'created_at']
    list_filter = ['direction', 'form_of_education', 'work_type']
    search_fields = ['fullname', 'group', 'topic', 'supervisor_fullname']
