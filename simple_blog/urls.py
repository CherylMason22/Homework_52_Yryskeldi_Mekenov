from django.contrib import admin
from django.urls import path
from webapp.views import index_view, task_view, task_create_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', index_view, name='index'),
    path('task/<int:pk>/', task_view, name='task_view'),
    path('tasks/add/', task_create_view, name='task_add'),
]