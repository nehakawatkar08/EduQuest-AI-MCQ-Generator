from django.urls import path

from . import views

urlpatterns = [
    path(
        "manager/",
        views.manager_dashboard,
        name="manager_dashboard"
    ),

    path(
        "teacher/",
        views.teacher_dashboard,
        name="teacher_dashboard"
    ),
    path(
        "teacher/upload-pdfs/",
        views.upload_pdf,
        name="upload_pdf"
    ),
    path(
        "teacher/mcq-result/<int:pdf_id>/",
        views.view_mcqs,
        name="view_mcqs"
    ),
    path(
        "teacher/generate_mcqs/<int:pdf_id>/",
        views.generate_mcqs_view,
        name="generate_mcqs"
    ),
    path(
        "teacher/history/",
        views.upload_history,
        name="upload_history"
    ),
    path(
        "teacher/question-paper/<int:pdf_id>/",
        views.download_question_paper,
        name="download_question_paper"
    ),

    path(
        "teacher/answer-key/<int:pdf_id>/",
        views.download_answer_key,
        name="download_answer_key"
    ),
]
