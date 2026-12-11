from django.contrib import admin
from .models import Doctor, Specialization


@admin.register(Specialization)
class SpecializationAdmin(admin.ModelAdmin):
    search_fields = ('name',)


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('name', 'specialization', 'email', 'user', 'available')
    list_filter = ('specialization', 'available')
    search_fields = ('name', 'email', 'phone')
    autocomplete_fields = ('user',)
    fieldsets = (
        ('Doctor login', {'fields': ('user',)}),
        ('Doctor information', {'fields': (
            'name', 'qualification', 'experience', 'consultation_fee',
            'specialization', 'phone', 'email', 'available', 'image'
        )}),
    )
