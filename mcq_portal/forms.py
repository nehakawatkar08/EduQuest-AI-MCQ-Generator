from django import forms

from .models import MCQ

from .models import PDFUpload


class PDFUploadForm(forms.ModelForm):

    class Meta:

        model = PDFUpload

        fields = [
            "title",
            "pdf_file",
            "max_mcqs"
        ]