from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ["student_id", "name", "age", "course", "marks"]
        labels = {
            "student_id": "Student ID",
            "name": "Full Name",
            "age": "Age",
            "course": "Course",
            "marks": "Marks (0 to 100)",
        }
        widgets = {
            "student_id": forms.TextInput(attrs={"placeholder": "Example: STU001"}),
            "name": forms.TextInput(attrs={"placeholder": "Enter student name"}),
            "age": forms.NumberInput(attrs={"min": 1, "max": 100, "placeholder": "Enter age"}),
            "course": forms.TextInput(attrs={"placeholder": "Example: Python Full Stack"}),
            "marks": forms.NumberInput(attrs={"min": 0, "max": 100, "step": "0.01", "placeholder": "0 - 100"}),
        }

    # def clean_student_id(self):
    #     student_id = self.cleaned_data["student_id"].strip()
    #     duplicate = Student.objects.filter(student_id__iexact=student_id)
    #     if self.instance.pk:
    #         duplicate = duplicate.exclude(pk=self.instance.pk)
    #     if duplicate.exists():
    #         raise forms.ValidationError("This student ID already exists.")
    #     return student_id

    # def clean_name(self):
    #     name = self.cleaned_data["name"].strip()
    #     if not name:
    #         raise forms.ValidationError("Name cannot be empty.")
    #     return name

    # def clean_course(self):
    #     course = self.cleaned_data["course"].strip()
    #     if not course:
    #         raise forms.ValidationError("Course cannot be empty.")
    #     return course
