import re

from django.shortcuts import render, redirect, get_object_or_404
from .models import Task
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

@login_required
def task_list(request):
    if request.method == "POST":
        title = request.POST.get('title')
        Task.objects.create(title = title, user=request.user)
        messages.success(request, "Task added successfully!")
        return redirect('task_list')
    
    filter_type = request.GET.get('filter')
    
    if filter_type == 'completed':
        tasks = Task.objects.filter(completed=True)
    elif filter_type == 'pending':
        tasks = Task.objects.filter(completed=False)
    else:
        tasks = Task.objects.filter(user = request.user)


    # tasks = Task.objects.all()
    return render(request, 'taskpage.html', {'tasks':tasks, 'current_filter' : filter_type})

def task_delete(request, task_id):
    task = get_object_or_404(Task, id=task_id, user = request.user)
    task.delete()
    messages.success(request, "Task deleted successfully!")
    return redirect('task_list')

def task_toggle(request, task_id):
    task = get_object_or_404(Task, id = task_id, user = request.user)
    task.completed = not task.completed
    task.save()
    return redirect('task_list')

def task_edit(request, task_id):
    task = get_object_or_404(Task,  id = task_id, user = request.user)

    if request.method == "POST":
        title = request.POST.get('title')
        task.title = title
        task.save()
        messages.success(request, "Task updated!")
        return redirect('task_list')
    return render(request, 'edit.html', {'task':task})
    
def user_signup(request):
    if request.method == "POST":
        print("POST request hit")
        username = request.POST.get("username")
        password = request.POST.get("password")

        if User.objects.filter(username = username).exists():
            messages.error(request, "Username already taken!")
            return redirect('signup')
        User.objects.create_user(username=username, password=password)

        messages.success(request, "Account created!")
        return redirect('login')

    return render(request, 'signup.html')


def user_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            return redirect('task_list')
        else:
            messages.error(request, "Invalid Credentials")
        
    return render(request, 'login.html')

def user_logout(request):
    logout(request)
    return redirect('login')
