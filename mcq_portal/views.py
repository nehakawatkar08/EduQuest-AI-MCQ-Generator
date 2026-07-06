import os
import random
from django.conf import settings
from django.http import FileResponse
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from accounts.decorators import role_required
from accounts.utils import reset_upload_count
from .forms import PDFUploadForm
from .models import TeacherProfile
from .gemini_generator import (
    generate_mcqs
)
from mcq_engine.pdf_extractor import (
    extract_text
)

from .models import (
    PDFUpload,
    MCQ
)
from .pdf_generator import generate_question_pdf, generate_answer_key_pdf


@login_required
@role_required("MANAGER")
def manager_dashboard(request):

    teacher_count = TeacherProfile.objects.count()

    active_teacher_count = TeacherProfile.objects.filter(
        is_active=True
    ).count()

    inactive_teacher_count = TeacherProfile.objects.filter(
        is_active=False
    ).count()

    context = {
        "teacher_count": teacher_count,
        "active_teacher_count": active_teacher_count,
        "inactive_teacher_count": inactive_teacher_count,
    }

    return render(
        request,
        "mcq_portal/manager_dashboard.html",
        context
    )


@login_required
@role_required("TEACHER")
def teacher_dashboard(request):

    profile = request.user.teacherprofile
    reset_upload_count(profile)

    remaining_uploads = (
        profile.daily_limit -
        profile.uploads_used_today
    )

    if remaining_uploads < 0:
        remaining_uploads = 0

    context = {
        "profile": profile,
        "remaining_uploads": remaining_uploads,
    }

    return render(
        request,
        "mcq_portal/teacher_dashboard.html",
        context
    )


@login_required
@role_required("TEACHER")
def upload_pdf(request):

    profile = request.user.teacherprofile
    reset_upload_count(profile)

    remaining = (
        profile.daily_limit -
        profile.uploads_used_today
    )

    if remaining <= 0:

        messages.error(
            request,
            "Daily upload limit reached."
        )

        return redirect(
            "teacher_dashboard"
        )

    form = PDFUploadForm(
        request.POST or None,
        request.FILES or None
    )

    if request.method == "POST":

        if form.is_valid():

            pdf = form.save(
                commit=False
            )

            pdf.teacher = request.user

            pdf.save()

            profile.uploads_used_today += 1
            profile.save()

            return redirect(
                "generate_mcqs",
                pdf.id
            )

    return render(
        request,
        "mcq_portal/upload_pdf.html",
        {
            "form": form
        }
    )


@login_required
@role_required("TEACHER")
def generate_mcqs_view(request, pdf_id):

    pdf = get_object_or_404(
        PDFUpload,
        id=pdf_id,
        teacher=request.user
    )

    try:

        # ----------------------------------
        # Extract Text From PDF
        # ----------------------------------

        text = extract_text(
            pdf.pdf_file.path
        )

        # ----------------------------------
        # Generate MCQs Using Gemini
        # ----------------------------------

        all_mcqs = generate_mcqs(
            text,
            pdf.max_mcqs
        )

        # ----------------------------------
        # Shuffle Questions
        # ----------------------------------

        random.shuffle(
            all_mcqs
        )

        # ----------------------------------
        # Remove Old MCQs
        # ----------------------------------

        MCQ.objects.filter(
            pdf=pdf
        ).delete()

        # ----------------------------------
        # Save MCQs
        # ----------------------------------

        for mcq in all_mcqs:

            options = mcq.get(
                "options",
                []
            )

            while len(options) < 4:
                options.append("")

            MCQ.objects.create(

                pdf=pdf,

                question=mcq.get(
                    "question",
                    ""
                ),

                option_a=options[0],
                option_b=options[1],
                option_c=options[2],
                option_d=options[3],

                correct_answer=mcq.get(
                    "answer",
                    ""
                )
            )

        # ----------------------------------
        # Update Status
        # ----------------------------------

        pdf.status = "completed"
        pdf.save()

    except Exception as e:

        print(
            "MCQ Generation Error:",
            str(e)
        )

        pdf.status = "failed"
        pdf.save()

    return redirect(
        "view_mcqs",
        pdf.id
    )


@login_required
@role_required("TEACHER")
def view_mcqs(request, pdf_id):
    pdf = PDFUpload.objects.get(
        id=pdf_id,
        teacher=request.user
    )

    mcqs = pdf.mcqs.all()

    return render(
        request,
        "mcq_portal/view_mcqs.html",
        {
            "pdf": pdf,
            "mcqs": mcqs
        }
    )


@login_required
@role_required("TEACHER")
def upload_history(request):

    uploads = PDFUpload.objects.filter(
        teacher=request.user
    ).order_by("-uploaded_at")

    return render(
        request,
        "mcq_portal/upload_history.html",
        {
            "uploads": uploads
        }
    )


@login_required
@role_required("TEACHER")
def download_question_paper(
    request,
    pdf_id
):

    pdf = PDFUpload.objects.get(
        id=pdf_id,
        teacher=request.user
    )

    mcqs = MCQ.objects.filter(
        pdf=pdf
    )

    path = os.path.join(
        settings.MEDIA_ROOT,
        f"question_paper_{pdf.id}.pdf"
    )

    generate_question_pdf(
        mcqs,
        path
    )

    return FileResponse(
        open(path, "rb"),
        as_attachment=True,
        filename="question_paper.pdf"
    )


@login_required
@role_required("TEACHER")
def download_answer_key(
    request,
    pdf_id
):

    pdf = PDFUpload.objects.get(
        id=pdf_id,
        teacher=request.user
    )

    mcqs = MCQ.objects.filter(
        pdf=pdf
    )

    path = os.path.join(
        settings.MEDIA_ROOT,
        f"answer_key_{pdf.id}.pdf"
    )

    generate_answer_key_pdf(
        mcqs,
        path
    )

    return FileResponse(
        open(path, "rb"),
        as_attachment=True,
        filename="answer_key.pdf"
    )
