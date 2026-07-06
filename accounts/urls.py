from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("login", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("access-denied/", views.access_denied, name="access_denied"),
    path(
        "teachers-list/",
        views.teacher_list,
        name="teacher_list"
    ),

    path(
        "teachers/create/",
        views.create_teacher,
        name="create_teacher"
    ),

    path(
        "teachers/toggle/<int:teacher_id>/",
        views.toggle_teacher_status,
        name="toggle_teacher_status"
    ),
]
