from datetime import date
import calendar
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from .models import Task


# --- Аутентификация ---


def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = UserCreationForm()
    return render(request, "registration/register.html", {"form": form})


# --- Навигация по календарю ---


@login_required
def year_list(request):
    years = list(range(2020, 2031))
    return render(request, "planner/year_list.html", {"years": years})


@login_required
def month_list(request, year):
    months = [
        (1, "Январь"),
        (2, "Февраль"),
        (3, "Март"),
        (4, "Апрель"),
        (5, "Май"),
        (6, "Июнь"),
        (7, "Июль"),
        (8, "Август"),
        (9, "Сентябрь"),
        (10, "Октябрь"),
        (11, "Ноябрь"),
        (12, "Декабрь"),
    ]
    return render(request, "planner/month_list.html", {"year": year, "months": months})


@login_required
def day_calendar(request, year, month):
    cal = calendar.Calendar()
    days = cal.monthdatescalendar(year, month)
    month_name = calendar.month_name[month]
    today = date.today()
    return render(
        request,
        "planner/calendar.html",
        {
            "year": year,
            "month": month,
            "month_name": month_name,
            "days": days,
            "today": today,
        },
    )


# --- Задачи ---


@login_required
def task_list(request, year, month, day):
    task_date = date(year, month, day)
    tasks = Task.objects.filter(date=task_date, user=request.user)
    return render(
        request,
        "planner/task_list.html",
        {
            "tasks": tasks,
            "year": year,
            "month": month,
            "day": day,
            "date": task_date,
        },
    )


@login_required
def task_add(request, year, month, day):
    if request.method == "POST":
        title = request.POST.get("title")
        if title:
            Task.objects.create(
                title=title, date=date(year, month, day), user=request.user
            )
    return redirect("task_list", year=year, month=month, day=day)


@login_required
def task_toggle(request, year, month, day, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    task.completed = not task.completed
    task.save()
    return redirect("task_list", year=year, month=month, day=day)


@login_required
def task_delete(request, year, month, day, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    task.delete()
    return redirect("task_list", year=year, month=month, day=day)
