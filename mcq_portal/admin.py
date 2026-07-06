from django.contrib import admin

from .models import TeacherProfile, PDFUpload, MCQ


admin.site.register(
    TeacherProfile
)
admin.site.register(
    PDFUpload
)
admin.site.register(
    MCQ
)