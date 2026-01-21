from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.utils.timezone import now
from .models import Priority, Status
from .models import Task, ActivityLog
from .forms import TaskForm, CustomUser


def home(request):
    return render(request, 'Tasks/index.html')



@login_required
def task_create(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()

            ActivityLog.objects.create(
                user=request.user,
                task=task,
                action="Task created"
            )

            return redirect('dashboard')
    else:
        form = TaskForm()

    return render(request, 'Tasks/task_form.html', {'form': form})

from django.shortcuts import render, redirect, get_object_or_404
from .models import Task
from .forms import TaskForm
from django.utils import timezone
@login_required
def dashboard(request):
    tasks = Task.objects.filter(user=request.user)
    return render(request, 'Tasks/dashboard.html', {'tasks': tasks})

# Optional: Update Task view
@login_required
def task_update(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = TaskForm(instance=task)

    return render(request, 'Tasks/task_form.html', {'form': form})


def dashboard(request):

    default_priorities = [
        {'name': 'High', 'color': '#f87171'},
        {'name': 'Medium', 'color': '#facc15'},
        {'name': 'Low', 'color': '#34d399'},
    ]
    for p in default_priorities:
        Priority.objects.get_or_create(name=p['name'], defaults={'color': p['color']})

    default_statuses = ['To Do', 'In Progress', 'Done']
    for s in default_statuses:
        Status.objects.get_or_create(name=s)

    
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('dashboard')  
    else:
        form = TaskForm()

    
    tasks = Task.objects.all().order_by('-due_date')
    upcoming_80 = tasks.filter(progress__gte=80)

    context = {
        'tasks': tasks,
        'form': form,
        'upcoming_80': upcoming_80,
    }
    return render(request, 'Tasks/dashboard.html', context)
@login_required
def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)

    if request.method == 'POST':
        task.delete()
        return redirect('dashboard')

    return render(request, 'Tasks/task_delete.html', {'task': task})


def register(request):
    if request.method == 'POST':
        form = CustomUser(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = CustomUser()

    return render(request, 'Tasks/regist.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        user = authenticate(
            request,
            username=request.POST.get('username'),
            password=request.POST.get('password')
        )
        if user:
            login(request, user)
            return redirect('dashboard')

    return render(request, 'Tasks/login.html')


@login_required
def logout_view(request):
    logout(request)
    return redirect('login')
@login_required      
def ensure_defaults():
    # PRIORITY
    priorities = [
        {'name': 'High', 'color': '#f87171'},
        {'name': 'Medium', 'color': '#facc15'},
        {'name': 'Low', 'color': '#34d399'},
    ]
    for p in priorities:
        Priority.objects.get_or_create(name=p['name'], defaults={'color': p['color']})

    # STATUS
    statuses = ['To Do', 'In Progress', 'Done']
    for s in statuses:
        Status.objects.get_or_create(name=s)