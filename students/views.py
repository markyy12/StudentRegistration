from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Student
from .forms import StudentRegistrationForm
from django.db.models import Q


def home(request):
    total_students = Student.objects.count()

    context = {
        "total_students": total_students,
    }

    return render(request, "students/home.html", context)


def register_student(request):
    if request.method == "POST":
        form = StudentRegistrationForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "Student registered successfully!")
            return redirect("student_list")
    else:
        form = StudentRegistrationForm()

    return render(request, "students/register.html", {"form": form})


def student_list(request):
    search = request.GET.get("search", "").strip()

    students = Student.objects.all().order_by("-date_registered")

    if search:
        students = students.filter(
            Q(matric_number__icontains=search)
            | Q(first_name__icontains=search)
            | Q(last_name__icontains=search)
            | Q(department__icontains=search)
        )

    return render(request, "students/student_list.html", {"students": students})


def student_detail(request, student_id):
    student = Student.objects.get(id=student_id)

    return render(request, "students/student_detail.html", {"student": student})
