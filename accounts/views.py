from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404

from mcq_portal.models import TeacherProfile
from .decorators import role_required
from .forms import LoginForm, TeacherCreationForm
from django.contrib import messages


def home(request):
    return render(request, "accounts/home.html")


def login_view(request):

    if request.user.is_authenticated:

        if request.user.role == "MANAGER":
            return redirect("manager_dashboard")

        return redirect("teacher_dashboard")

    form = LoginForm(request, data=request.POST or None)

    if request.method == "POST":

        if form.is_valid():

            user = form.get_user()

            if user.role == "TEACHER":

                if not user.teacherprofile.is_active:
                    messages.error(
                        request,
                        "Your account has been deactivated."
                    )

                    return redirect("login")

            login(request, user)

            if user.role == "MANAGER":
                return redirect("manager_dashboard")

            elif user.role == "TEACHER":
                return redirect("teacher_dashboard")

    return render(
        request,
        "accounts/login.html",
        {"form": form}
    )


@login_required
def logout_view(request):

    logout(request)

    return redirect("login")


def access_denied(request):
    return render(
        request,
        "accounts/access_denied.html"
    )


@role_required("MANAGER")
@login_required
def create_teacher(request):

    form = TeacherCreationForm(
        request.POST or None
    )

    if request.method == "POST":

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Teacher created successfully."
            )

            return redirect("teacher_list")

    return render(
        request,
        "accounts/create_teacher.html",
        {
            "form": form
        }
    )


@role_required("MANAGER")
@login_required
def teacher_list(request):

    teachers = TeacherProfile.objects.select_related(
        "user"
    )

    return render(
        request,
        "accounts/teachers_list.html",
        {
            "teachers": teachers
        }
    )


@role_required("MANAGER")
@login_required
def toggle_teacher_status(request, teacher_id):

    teacher = get_object_or_404(
        TeacherProfile,
        id=teacher_id
    )

    teacher.is_active = not teacher.is_active

    teacher.save()

    messages.success(
        request,
        "Teacher status updated successfully."
    )

    return redirect("teacher_list")