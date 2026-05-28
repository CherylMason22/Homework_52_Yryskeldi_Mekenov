from django.contrib import admin
from webapp.models import Task

class TaskAdmin(admin.ModelAdmin):
    list_display = ['id', 'description', 'status', 'due_date']
    list_filter = ['status']
    search_fields = ['description']
    fields = ['description', 'detailed_description', 'status', 'due_date']

admin.site.register(Task, TaskAdmin)