from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView
from . import views

urlpatterns = [
    # Аутентификация
    path(
        "login/",
        LoginView.as_view(template_name="registration/login.html"),
        name="login",
    ),
    path("logout/", LogoutView.as_view(), name="logout"),
    path("register/", views.register, name="register"),
    # Календарь
    path("", views.year_list, name="year_list"),
    path("<int:year>/", views.month_list, name="month_list"),
    path("<int:year>/<int:month>/", views.day_calendar, name="day_calendar"),
    # Задачи
    path("<int:year>/<int:month>/<int:day>/", views.task_list, name="task_list"),
    path("<int:year>/<int:month>/<int:day>/add/", views.task_add, name="task_add"),
    path(
        "<int:year>/<int:month>/<int:day>/toggle/<int:pk>/",
        views.task_toggle,
        name="task_toggle",
    ),
    path(
        "<int:year>/<int:month>/<int:day>/delete/<int:pk>/",
        views.task_delete,
        name="task_delete",
    ),
]
