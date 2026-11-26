from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Doctor, Patient, Specialty, User

admin.site.register(User, UserAdmin)
admin.site.register(Specialty)


@admin.register(Doctor)
class DoctorAdmin(UserAdmin):
    list_display = ('username', 'last_name', 'first_name', 'license_number', 'phone')
    fieldsets = UserAdmin.fieldsets + (
        ('Médecin', {'fields': ('license_number', 'phone', 'specialties')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Médecin', {'fields': ('license_number', 'phone', 'specialties')}),
    )

    def get_readonly_fields(self, request, obj=None):
        return ('license_number',) if obj else ()


@admin.register(Patient)
class PatientAdmin(UserAdmin):
    list_display = ('username', 'last_name', 'first_name', 'national_id', 'phone')
    fieldsets = UserAdmin.fieldsets + (
        ('Patient', {'fields': ('national_id', 'phone', 'birth_date')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Patient', {'fields': ('national_id', 'phone', 'birth_date')}),
    )

    def get_readonly_fields(self, request, obj=None):
        return ('national_id',) if obj else ()