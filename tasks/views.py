from django.shortcuts import render, redirect, get_object_or_404

from .models import Task
from .forms import TaskForm


# Home page
def index(request):

    tasks = Task.objects.all().order_by('-created_at')

    form = TaskForm()

    context = {
        'tasks': tasks,
        'form': form,
    }

    return render(request, 'tasks/index.html', context)


# Add task
def add_task(request):

    if request.method == 'POST':

        form = TaskForm(request.POST)

        if form.is_valid():
            form.save()

    return redirect('index')


# Complete task
def complete_task(request, task_id):

    task = get_object_or_404(Task, id=task_id)

    task.completed = True

    task.save()

    return redirect('index')


# Delete task
def delete_task(request, task_id):

    task = get_object_or_404(Task, id=task_id)

    task.delete()

    return redirect('index')