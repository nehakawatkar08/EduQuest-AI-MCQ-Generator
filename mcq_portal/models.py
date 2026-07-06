from django.db import models
from django.conf import settings
from django.db import models
from django.conf import settings
from django.utils import timezone


class TeacherProfile(models.Model):

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    daily_limit = models.IntegerField(
        default=5
    )

    uploads_used_today = models.IntegerField(
        default=0
    )

    is_active = models.BooleanField(
        default=True
    )

    last_reset_date = models.DateField(
        default=timezone.localdate
    )

    def __str__(self):
        return self.user.username


class PDFUpload(models.Model):

    teacher = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    title = models.CharField(
        max_length=255
    )

    pdf_file = models.FileField(
        upload_to="pdfs/"
    )

    uploaded_at = models.DateTimeField(
        auto_now_add=True
    )

    status = models.CharField(
        max_length=20,
        default="processing"
    )

    max_mcqs = models.PositiveIntegerField(
        default=20
    )

    def __str__(self):
        return self.title

    def mcq_count(self):
        return self.mcqs.count()


class MCQ(models.Model):

    pdf = models.ForeignKey(
        PDFUpload,
        on_delete=models.CASCADE,
        related_name="mcqs"
    )

    question = models.TextField()

    option_a = models.TextField()

    option_b = models.TextField()

    option_c = models.TextField()

    option_d = models.TextField()

    correct_answer = models.CharField(
        max_length=255
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.question[:50]