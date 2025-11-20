from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth import login, logout
from django.db.models import Q, Case, When, Value, IntegerField
from django.utils import timezone
from datetime import date, timedelta
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from .models import Task
from .forms import TaskForm, UserRegisterForm, UserUpdateForm


def register(request):
    if request.method == "POST":
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Account created successfully!")
            return redirect("task_list")
    else:
        form = UserRegisterForm()
    return render(request, "tasks/register.html", {"form": form})


def user_login(request):
    if request.method == "POST":
        from django.contrib.auth import authenticate

        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f"Welcome back, {username}!")
            return redirect("task_list")
        else:
            messages.error(request, "Invalid username or password.")
    return render(request, "tasks/login.html")


def user_logout(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect("login")


@login_required
def task_list(request):
    tasks = Task.objects.filter(owner=request.user)

    total_tasks = tasks.count()
    completed_count = tasks.filter(status="completed").count()
    pending_count = tasks.filter(status="pending").count()
    in_progress_count = tasks.filter(status="in_progress").count()
    overdue_count = tasks.filter(
        due_date__lt=date.today(), status__in=["pending", "in_progress"]
    ).count()

    search_query = request.GET.get("search", "")
    if search_query:
        tasks = tasks.filter(
            Q(title__icontains=search_query) | Q(description__icontains=search_query)
        )

    status_filter = request.GET.get("status", "")
    if status_filter:
        tasks = tasks.filter(status=status_filter)

    priority_filter = request.GET.get("priority", "")
    if priority_filter:
        tasks = tasks.filter(priority=priority_filter)

    due_date_filter = request.GET.get("due_date", "")
    today = date.today()

    if due_date_filter == "today":
        tasks = tasks.filter(due_date=today)
    elif due_date_filter == "this_week":
        start_week = today
        end_week = today + timedelta(days=7)
        tasks = tasks.filter(due_date__range=[start_week, end_week])
    elif due_date_filter == "overdue":
        tasks = tasks.filter(due_date__lt=today, status__in=["pending", "in_progress"])
    elif due_date_filter == "completed":
        tasks = tasks.filter(status="completed")
    elif due_date_filter == "upcoming":
        tasks = tasks.filter(due_date__gte=today, status__in=["pending", "in_progress"])

    sort_by = request.GET.get("sort", "newest")
    if sort_by == "oldest":
        tasks = tasks.order_by("created_at")
    elif sort_by == "due_date_asc":
        tasks = tasks.order_by("due_date")
    elif sort_by == "due_date_desc":
        tasks = tasks.order_by("-due_date")
    elif sort_by == "priority":
        tasks = tasks.annotate(
            priority_order=Case(
                When(priority="high", then=Value(1)),
                When(priority="medium", then=Value(2)),
                When(priority="low", then=Value(3)),
                default=Value(4),
                output_field=IntegerField(),
            )
        ).order_by("priority_order", "-created_at")
    else:
        tasks = tasks.order_by("-created_at")

    page = request.GET.get("page", 1)
    paginator = Paginator(tasks, 9)

    try:
        tasks_page = paginator.page(page)
    except PageNotAnInteger:
        tasks_page = paginator.page(1)
    except EmptyPage:
        tasks_page = paginator.page(paginator.num_pages)

    query_params = request.GET.copy()
    if "page" in query_params:
        del query_params["page"]

    context = {
        "tasks": tasks_page,
        "search_query": search_query,
        "status_filter": status_filter,
        "priority_filter": priority_filter,
        "due_date_filter": due_date_filter,
        "sort_by": sort_by,
        "completed_count": completed_count,
        "pending_count": pending_count,
        "in_progress_count": in_progress_count,
        "overdue_count": overdue_count,
        "total_tasks": total_tasks,
        "query_params": query_params,
    }
    return render(request, "tasks/task_list.html", context)


@login_required
def task_detail(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if task.owner != request.user:
        messages.error(request, "You do not have permission to view this task.")
        return redirect("task_list")
    return render(request, "tasks/task_detail.html", {"task": task})


@login_required
def task_create(request):
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.owner = request.user
            task.save()
            messages.success(request, "Task created successfully!")
            return redirect("task_list")
    else:
        form = TaskForm()
    return render(
        request, "tasks/task_form.html", {"form": form, "title": "Create Task"}
    )


@login_required
def task_update(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if task.owner != request.user:
        messages.error(request, "You do not have permission to edit this task.")
        return redirect("task_list")

    if request.method == "POST":
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            messages.success(request, "Task updated successfully!")
            return redirect("task_list")
    else:
        form = TaskForm(instance=task)
    return render(
        request, "tasks/task_form.html", {"form": form, "title": "Update Task"}
    )


@login_required
def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if task.owner != request.user:
        messages.error(request, "You do not have permission to delete this task.")
        return redirect("task_list")

    if request.method == "POST":
        task.delete()
        messages.success(request, "Task deleted successfully!")
        return redirect("task_list")

    return render(request, "tasks/task_confirm_delete.html", {"task": task})


@login_required
def profile(request):
    if request.method == "POST":
        form = UserUpdateForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, "Your profile has been updated!")
            return redirect("profile")
    else:
        form = UserUpdateForm(instance=request.user)

    user_tasks = Task.objects.filter(owner=request.user)
    total_tasks = user_tasks.count()
    completed_tasks = user_tasks.filter(status="completed").count()

    completion_rate = 0
    if total_tasks > 0:
        completion_rate = (completed_tasks / total_tasks) * 100

    stats = {
        "total_tasks": total_tasks,
        "completed_tasks": completed_tasks,
        "pending_tasks": user_tasks.filter(status="pending").count(),
        "in_progress_tasks": user_tasks.filter(status="in_progress").count(),
        "overdue_tasks": user_tasks.filter(
            due_date__lt=date.today(), status__in=["pending", "in_progress"]
        ).count(),
        "completion_rate": completion_rate,
    }

    context = {
        "form": form,
        "stats": stats,
    }
    return render(request, "tasks/profile.html", context)
