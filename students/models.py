from django.db import models


class Student(models.Model):
    GENDER_CHOICES = [
        ("Male", "Male"),
        ("Female", "Female"),
    ]

    LEVEL_CHOICES = [
        ("100 Level", "100 Level"),
        ("200 Level", "200 Level"),
        ("300 Level", "300 Level"),
        ("400 Level", "400 Level"),
        ("500 Level", "500 Level"),
    ]

    matric_number = models.CharField(max_length=30, unique=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20)
    department = models.CharField(max_length=100)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES)
    date_registered = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name} - {self.matric_number}"
