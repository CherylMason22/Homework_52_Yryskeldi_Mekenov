from django.shortcuts import render, get_object_or_404, redirect
from webapp.models import Task

def index_view(request):
    tasks = Task.objects.all()
    return render(request, 'index.html', context={'tasks': tasks})

def task_view(request, pk):
    task = get_object_or_404(Task, pk=pk)
    return render(request, 'task_view.html', context={'task': task})

def task_create_view(request):
    if request.method == 'GET':
        return render(request, 'task_create.html')
    elif request.method == 'POST':
        description = request.POST.get('description')
        status = request.POST.get('status')
        due_date = request.POST.get('due_date')

        if not due_date:
            due_date = None

        task = Task.objects.create(description=description, status=status, due_date=due_date)
        return redirect('task_view', pk=task.pk)