from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .forms import RegisterForm, TodoForm
from .models import Todo

def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account created. Please login.')
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'todo/register.html', {'form': form})

def login_view(request):
    if request.user.is_authenticated:
        return redirect('todo_list')
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('todo_list')
        messages.error(request, 'Invalid username or password')
    return render(request, 'todo/login.html')

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def todo_list_view(request):
    # show pending and completed separately
    todos = Todo.objects.filter(user=request.user, completed=False).order_by('-created_at')
    completed_todos = Todo.objects.filter(user=request.user, completed=True).order_by('-created_at')
    form = TodoForm()
    return render(request, 'todo/todo_list.html', {
        'todos': todos,
        'completed_todos': completed_todos,
        'form': form
    })

@login_required
def add_todo_view(request):
    if request.method == 'POST':
        form = TodoForm(request.POST)
        if form.is_valid():
            todo = form.save(commit=False)
            todo.user = request.user
            todo.save()
    return redirect('todo_list')

@login_required
def edit_todo_view(request, pk):
    todo = get_object_or_404(Todo, pk=pk, user=request.user)
    if request.method == 'POST':
        form = TodoForm(request.POST, instance=todo)
        if form.is_valid():
            form.save()
            return redirect('todo_list')
    else:
        form = TodoForm(instance=todo)
    return render(request, 'todo/edit_todo.html', {'form': form, 'todo': todo})

@login_required
def complete_todo_view(request, pk):
    todo = get_object_or_404(Todo, pk=pk, user=request.user)
    todo.completed = True
    todo.save()
    return redirect('todo_list')

@login_required
def uncomplete_todo_view(request, pk):
    todo = get_object_or_404(Todo, pk=pk, user=request.user)
    todo.completed = False
    todo.save()
    return redirect('todo_list')

@login_required
def delete_todo_view(request, pk):
    todo = get_object_or_404(Todo, pk=pk, user=request.user)
    todo.delete()
    return redirect('todo_list')
