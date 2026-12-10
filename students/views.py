from django.contrib import messages
from django.db.models import Avg
from django.shortcuts import render, redirect, get_object_or_404
from .forms import StudentForm
from .models import Student

def student_list(request):
    students = Student.objects.all()
    search_query = request.GET.get("q", "").strip()
    sort_by = request.GET.get("sort", "name")

    if search_query:
        students = students.filter(student_id__icontains=search_query) | students.filter(name__icontains=search_query)

    if sort_by == "marks":
        students = students.order_by("-marks", "name")
    elif sort_by == "name":
        students = students.order_by("name")

    average_marks = Student.objects.aggregate(value=Avg("marks"))["value"]
    top_student = Student.objects.order_by("-marks").first()

    context = {
        "students": students,
        "search_query": search_query,
        "sort_by": sort_by,
        "total_students": Student.objects.count(),
        "average_marks": average_marks,
        "top_student": top_student,
    }
    return render(request, "students/student_list.html", context)

def add_student(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Student added successfully.")
            return redirect("student_list")
    else:
        form = StudentForm()
    return render(request, "students/student_form.html", {"form": form, "page_title": "Add Student"})

def update_student(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, "Student details updated successfully.")
            return redirect("student_list")
    else:
        form = StudentForm(instance=student)
    return render(request, "students/student_form.html", {
        "form": form,
        "page_title": "Update Student",
        "student": student,
    })

def delete_student(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        student.delete()
        messages.success(request, "Student deleted successfully.")
        return redirect("student_list")
    return render(request, "students/student_confirm_delete.html", {"student": student})

def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    return render(request, "students/student_detail.html", {"student": student})
