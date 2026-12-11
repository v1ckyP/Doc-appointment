from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods
from .forms import DoctorProfileForm
from .models import Doctor, Specialization


def doctor_list(request):
    doctors = Doctor.objects.filter(available=True).select_related('specialization')
    search_text = request.GET.get('q', '').strip()
    if search_text:
        doctors = doctors.filter(name__icontains=search_text)
    specialization_id = request.GET.get('specialization')
    if specialization_id:
        doctors = doctors.filter(specialization_id=specialization_id)
    return render(request, 'doctors/list.html', {
        'doctors': doctors,
        'specializations': Specialization.objects.all(),
        'selected_specialization': specialization_id or '',
    })


def doctor_detail(request, pk):
    doctor = get_object_or_404(
        Doctor.objects.select_related('specialization'), pk=pk, available=True
    )
    return render(request, 'doctors/detail.html', {'doctor': doctor})


@require_http_methods(["GET", "POST"])
def doctor_login(request):
    if request.user.is_authenticated:
        if hasattr(request.user, 'doctor_profile'):
            return redirect('doctors:dashboard')
        if hasattr(request.user, 'patient'):
            return redirect('accounts:patient_dashboard')
    error = None
    if request.method == 'POST':
        user = authenticate(
            request, username=request.POST.get('username', '').strip(),
            password=request.POST.get('password', '')
        )
        if user is not None and hasattr(user, 'doctor_profile'):
            login(request, user)
            return redirect('doctors:dashboard')
        error = "Invalid doctor login. Ask the administrator to create/link your account."
    return render(request, 'accounts/login.html', {'error': error, 'login_type': 'Doctor'})


@login_required(login_url='doctors:doctor_login')
def doctor_dashboard(request):
    if not hasattr(request.user, 'doctor_profile'):
        messages.error(request, "Your account is not linked to a doctor profile.")
        if hasattr(request.user, 'patient'):
            return redirect('accounts:patient_dashboard')
        return redirect('doctors:doctor_login')
    doctor = request.user.doctor_profile
    appointments = doctor.appointment_set.select_related(
        'patient', 'patient__user'
    ).order_by('appointment_date', 'appointment_time')
    return render(request, 'doctors/dashboard.html', {
        'doctor': doctor, 'appointments': appointments,
    })


@login_required(login_url='doctors:doctor_login')
def doctor_profile(request):
    if not hasattr(request.user, 'doctor_profile'):
        if hasattr(request.user, 'patient'):
            return redirect('accounts:patient_dashboard')
        return redirect('doctors:doctor_login')
    doctor = request.user.doctor_profile
    form = DoctorProfileForm(request.POST or None, instance=doctor)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, "Doctor profile updated.")
        return redirect('doctors:profile')
    return render(request, 'doctors/profile.html', {'form': form, 'doctor': doctor})
