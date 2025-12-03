from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from .forms import TaskForm
from .models import Task

# REGISTER
def register_view(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("task_list")
    else:
        form = UserCreationForm()
    return render(request, "register.html", {"form": form})

# LOGIN
def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect("task_list")
    else:
        form = AuthenticationForm()
    return render(request, "login.html", {"form": form})

# LOGOUT
def logout_view(request):
    logout(request)
    return redirect("login")

# VIEW TASKS
@login_required
def task_list(request):
    tasks = Task.objects.filter(user=request.user, completed=False)
    return render(request, "task_list.html", {"tasks": tasks})

# VIEW COMPLETED TASKS
@login_required
def completed_tasks(request):
    tasks = Task.objects.filter(user=request.user, completed=True)
    return render(request, "completed_tasks.html", {"tasks": tasks})

# ADD TASK
@login_required
def add_task(request):
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            return redirect("task_list")
    else:
        form = TaskForm()
    return render(request, "add_task.html", {"form": form})

# COMPLETE TASK
@login_required
def complete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)
    task.completed = True
    task.save()
    return redirect("task_list")

#Python -m venv <whatever>
#Venv\Script\activate 
#pip install Django

#Django-admin --version
#Django-admin startproject <whatever2>
#Cd <whatever2>
#Python manage.py migrate

#Python manage.py startapp <app name>
#Python manage.py runserver