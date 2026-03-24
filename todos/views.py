from email import message

from django.shortcuts import render, redirect, get_object_or_404
from .models import Task
from django.contrib import messages
# Create your views here.

def task_list(request):
    if request.method == "POST":
        title = request.POST.get('title')
        Task.objects.create(title = title)
        messages.success(request, "Task added successfully!")
        return redirect('task_list')
    
    filter_type = request.GET.get('filter')
    
    if filter_type == 'completed':
        tasks = Task.objects.filter(completed=True)
    elif filter_type == 'pending':
        tasks = Task.objects.filter(completed=False)
    else:
        tasks = Task.objects.all()


    # tasks = Task.objects.all()
    return render(request, 'taskpage.html', {'tasks':tasks, 'current_filter' : filter_type})

def task_delete(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.delete()
    messages.success(request, "Task deleted successfully!")
    return redirect('task_list')

def task_toggle(requst, task_id):
    task = get_object_or_404(Task, id = task_id)
    task.completed = not task.completed
    task.save()
    return redirect('task_list')

def task_edit(request, task_id):
    task = get_object_or_404(Task,  id = task_id)

    if request.method == "POST":
        title = request.POST.get('title')
        task.title = title
        task.save()
        messages.success(request, "Task updated!")
        return redirect('task_list')
    return render(request, 'edit.html', {'task':task})
    
