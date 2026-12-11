from datetime import datetime
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import IntegrityError, transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST
from accounts.models import Patient
from doctors.models import Doctor
from .models import Appointment


@login_required
def book_appointment(request, doctor_id):
    if not hasattr(request.user, 'patient'):
        messages.error(request, "Please log in with a patient account to book an appointment.")
        return redirect('accounts:patient_login')
    doctor = get_object_or_404(Doctor, pk=doctor_id, available=True)
    error = None
    if request.method == 'POST':
        date_value = request.POST.get('appointment_date', '')
        time_value = request.POST.get('appointment_time', '')
        reason = request.POST.get('reason', '').strip()
        try:
            appointment_date = datetime.strptime(date_value, '%Y-%m-%d').date()
            appointment_time = datetime.strptime(time_value, '%H:%M').time()
            if appointment_date < timezone.localdate():
                raise ValueError("Please choose today or a future date.")
            chosen = datetime.combine(appointment_date, appointment_time)
            if timezone.is_aware(timezone.now()):
                chosen = timezone.make_aware(chosen, timezone.get_current_timezone())
            if chosen <= timezone.now():
                raise ValueError("Please choose a future time.")
            with transaction.atomic():
                conflict = Appointment.objects.select_for_update().filter(
                    doctor=doctor,
                    appointment_date=appointment_date,
                    appointment_time=appointment_time,
                    status__in=['Pending', 'Confirmed']
                ).exists()
                if conflict:
                    raise ValueError("This time slot is already requested or booked. Please choose another.")
                Appointment.objects.create(
                    patient=request.user.patient, doctor=doctor,
                    appointment_date=appointment_date,
                    appointment_time=appointment_time, reason=reason
                )
            messages.success(request, "Appointment request sent. The doctor will review it.")
            return redirect('accounts:patient_dashboard')
        except ValueError as exc:
            error = str(exc)
    return render(request, 'appointments/book.html', {'doctor': doctor, 'error': error, 'today': timezone.localdate().isoformat()})


@login_required
@require_POST
def cancel_appointment(request, appointment_id):
    if not hasattr(request.user, 'patient'):
        return redirect('accounts:patient_login')
    appointment = get_object_or_404(
        Appointment, pk=appointment_id, patient=request.user.patient
    )
    if appointment.status in ['Pending', 'Confirmed'] and appointment.appointment_date >= timezone.localdate():
        appointment.status = 'Cancelled'
        appointment.save(update_fields=['status'])
        messages.success(request, "Appointment cancelled.")
    else:
        messages.error(request, "This appointment can no longer be cancelled.")
    return redirect('accounts:patient_dashboard')


@login_required(login_url='doctors:doctor_login')
@require_POST
def update_appointment_status(request, appointment_id):
    if not hasattr(request.user, 'doctor_profile'):
        return redirect('doctors:doctor_login')
    appointment = get_object_or_404(
        Appointment, pk=appointment_id, doctor=request.user.doctor_profile
    )
    new_status = request.POST.get('status')
    allowed = {'Confirmed', 'Cancelled', 'Completed'}
    if new_status not in allowed:
        messages.error(request, "Invalid appointment status.")
    elif appointment.status == 'Pending' and new_status not in {'Confirmed', 'Cancelled'}:
        messages.error(request, "A pending appointment can only be confirmed or rejected.")
    elif appointment.status == 'Confirmed' and new_status not in {'Cancelled', 'Completed'}:
        messages.error(request, "Invalid status change.")
    else:
        appointment.status = new_status
        appointment.save(update_fields=['status'])
        messages.success(request, f"Appointment marked as {new_status.lower()}.")
    return redirect('doctors:dashboard')
