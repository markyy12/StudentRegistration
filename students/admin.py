from django.contrib import admin
from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = (
        "matric_number",
        "first_name",
        "last_name",
        "department",
        "level",
        "email",
    )

    search_fields = (
        "matric_number",
        "first_name",
        "last_name",
        "email",
    )

    list_filter = ("department", "level", "gender")
