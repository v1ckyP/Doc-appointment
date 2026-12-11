from django.shortcuts import render
from doctors.models import Doctor, Specialization


def home(request):
    doctors = Doctor.objects.filter(available=True).select_related('specialization')[:8]
    specializations = Specialization.objects.all()
    return render(request, 'home.html', {
        'doctors': doctors,
        'specializations': specializations,
    })
