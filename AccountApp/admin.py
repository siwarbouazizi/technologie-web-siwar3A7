from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from AccountApp.models import User, Doctor, Patient, Specialty
from AppointmentApp.models import Appointment


class AppointmentStacked(admin.StackedInline):
    model = Appointment
    fk_name = 'doctor'
    extra = 1


@admin.register(Doctor)
class DoctorAdminPerso(admin.ModelAdmin):

    list_display = ('id', 'username', 'first_name', 'last_name', 'license_number', 'phone')
    search_fields = ('username', 'first_name', 'last_name', 'license_number')
    inlines = [AppointmentStacked]

    fieldsets = (
        ("Personal Info", {
            "fields": ('username', 'first_name', 'last_name', 'email', 'password')
        }),
        ("Professional Info", {
            "fields": ('license_number', 'phone', 'specialties')
        }),
    )

    def save_model(self, request, obj, form, change):
        # Hacher le mot de passe à la création et lorsqu'il est modifié
        if 'password' in form.changed_data:
            obj.set_password(obj.password)
        super().save_model(request, obj, form, change)


@admin.register(Patient)
class PatientAdminPerso(UserAdmin):

    list_display = ('id', 'username', 'first_name', 'last_name',
                    'national_id', 'phone', 'birth_date')
    search_fields = ('username', 'first_name', 'last_name', 'national_id')

    # formulaire de modification
    fieldsets = UserAdmin.fieldsets + (
        ("Patient Info", {
            "fields": ('national_id', 'phone', 'birth_date')
        }),
    )

    # formulaire d'ajout
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Patient Info", {
            "fields": ('first_name', 'last_name', 'email',
                       'national_id', 'phone', 'birth_date')
        }),
    )


@admin.register(Specialty)
class SpecialtyAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    list_display_links = ('id',)
    search_fields = ('name',)
    list_editable = ('name',)


@admin.register(User)
class UserAdminPerso(UserAdmin):
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Information', {'fields': ('email', 'first_name', 'last_name')}),
    )