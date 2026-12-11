
import os
from datetime import date
import django
from django.apps import apps

if not apps.ready:
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
    django.setup()

from django.contrib.auth.models import User
from doctors.models import Doctor, Specialization
from accounts.models import Patient

# 1. Create specializations
specializations = [
    "Cardiologist",
    "Dermatologist",
    "Neurologist",
    "Dentist",
    "Orthopedic",
    "Pediatrician",
    "General Physician",
]

specialization_objects = {}

for name in specializations:
    obj, created = Specialization.objects.get_or_create(name=name)
    specialization_objects[name] = obj
    print("Specialization:", name)

# 2. Create doctors
doctors = [
    {
        "name": "Dr. Rahul Sharma",
        "qualification": "MBBS, MD Cardiology",
        "experience": 12,
        "consultation_fee": 700,
        "specialization": "Cardiologist",
        "phone": "9876500001",
        "email": "rahul@example.com",
        "image": "images/doctor1.png",
    },
    {
        "name": "Dr. Priya Mehta",
        "qualification": "MBBS, MD Dermatology",
        "experience": 8,
        "consultation_fee": 500,
        "specialization": "Dermatologist",
        "phone": "9876500002",
        "email": "priya@example.com",
        "image": "images/doctor2.png",
    },
    {
        "name": "Dr. Amit Verma",
        "qualification": "MBBS, DM Neurology",
        "experience": 10,
        "consultation_fee": 600,
        "specialization": "Neurologist",
        "phone": "9876500003",
        "email": "amit@example.com",
        "image": "images/doctor3.png",
    },
    {
        "name": "Dr. Neha Gupta",
        "qualification": "BDS, MDS",
        "experience": 7,
        "consultation_fee": 400,
        "specialization": "Dentist",
        "phone": "9876500004",
        "email": "neha@example.com",
        "image": "images/doctor4.png",
    },
]

for data in doctors:
    specialization = specialization_objects[data.pop("specialization")]

    Doctor.objects.update_or_create(
        email=data["email"],
        defaults={
            **data,
            "specialization": specialization,
            "available": True,
        }
    )

    print("Doctor added:", data["name"])

# 3. Create sample patients
patients = [
    {
        "username": "patient1",
        "email": "patient1@example.com",
        "phone": "9876510001",
        "dob": date(2002, 5, 12),
        "address": "Indore, Madhya Pradesh",
    },
    {
        "username": "patient2",
        "email": "patient2@example.com",
        "phone": "9876510002",
        "dob": date(2001, 8, 20),
        "address": "Bhopal, Madhya Pradesh",
    },
    {
        "username": "patient3",
        "email": "patient3@example.com",
        "phone": "9876510003",
        "dob": date(2003, 2, 15),
        "address": "Dewas, Madhya Pradesh",
    },
]

for data in patients:
    user, created = User.objects.get_or_create(
        username=data["username"],
        defaults={"email": data["email"]}
    )

    if created:
        user.set_password("Patient@12345")
        user.save()

    Patient.objects.update_or_create(
        user=user,
        defaults={
            "phone": data["phone"],
            "date_of_birth": data["dob"],
            "address": data["address"],
        }
    )

    print("Patient added:", user.username)

print("\nAll sample data created successfully!")
