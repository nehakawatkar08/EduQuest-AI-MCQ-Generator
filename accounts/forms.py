from django import forms
from django.contrib.auth.forms import AuthenticationForm
from django import forms
from .models import CustomUser
from mcq_portal.models import TeacherProfile


class LoginForm(AuthenticationForm):
    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)


class TeacherCreationForm(forms.ModelForm):
    password = forms.CharField(
        widget=forms.PasswordInput
    )

    daily_limit = forms.IntegerField(
        initial=5
    )

    class Meta:
        model = CustomUser
        fields = [
            "username",
            "email",
            "password"
        ]

    def save(self, commit=True):
        user = super().save(commit=False)

        user.role = "TEACHER"
        user.set_password(
            self.cleaned_data["password"]
        )

        if commit:
            user.save()

            TeacherProfile.objects.create(
                user=user,
                daily_limit=self.cleaned_data["daily_limit"]
            )

        return user
