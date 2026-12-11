from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db import transaction
from django.shortcuts import render, redirect
from django.views.decorators.http import require_http_methods
from .forms import PatientRegistrationForm, PatientProfileForm
from .models import Patient


def patient_register(request):
    if request.user.is_authenticated:
        if hasattr(request.user, 'patient'):
            return redirect('accounts:patient_dashboard')
        if hasattr(request.user, 'doctor_profile'):
            return redirect('doctors:dashboard')
    form = PatientRegistrationForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        with transaction.atomic():
            data = form.cleaned_data
            user = User.objects.create_user(
                username=data['username'], email=data['email'],
                password=data['password'], first_name=data['first_name'],
                last_name=data['last_name']
            )
            Patient.objects.create(user=user, phone=data['phone'])
        login(request, user)
        messages.success(request, "Your patient account has been created.")
        return redirect('accounts:patient_dashboard')
    return render(request, 'accounts/register.html', {'form': form})


@require_http_methods(["GET", "POST"])
def patient_login(request):
    if request.user.is_authenticated:
        if hasattr(request.user, 'patient'):
            return redirect('accounts:patient_dashboard')
        if hasattr(request.user, 'doctor_profile'):
            return redirect('doctors:dashboard')
    error = None
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        user = authenticate(request, username=username, password=password)
        if user is not None and hasattr(user, 'patient'):
            login(request, user)
            return redirect('accounts:patient_dashboard')
        error = "Invalid patient login. Please check your details."
    return render(request, 'accounts/login.html', {'error': error, 'login_type': 'Patient'})


@login_required
def patient_dashboard(request):
    if not hasattr(request.user, 'patient'):
        messages.error(request, "This page is for patient accounts.")
        if hasattr(request.user, 'doctor_profile'):
            return redirect('doctors:dashboard')
        return redirect('accounts:patient_login')
    appointments = request.user.patient.appointment_set.select_related(
        'doctor', 'doctor__specialization'
    ).order_by('-appointment_date', '-appointment_time')
    return render(request, 'accounts/patient_dashboard.html', {
        'patient': request.user.patient,
        'appointments': appointments,
    })


@login_required
def patient_profile(request):
    if not hasattr(request.user, 'patient'):
        return redirect('accounts:patient_login')
    patient = request.user.patient
    form = PatientProfileForm(request.POST or None, instance=patient)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, "Your profile has been updated.")
        return redirect('accounts:patient_profile')
    return render(request, 'accounts/profile.html', {'form': form})


@login_required
def logout_view(request):
    logout(request)
    messages.success(request, "You have been logged out.")
    return redirect('home')
