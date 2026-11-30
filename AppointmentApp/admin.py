import datetime

from django.contrib import admin
from django.utils import timezone

from AppointmentApp.models import Appointment


class DateAppointmentFilter(admin.SimpleListFilter):

    title = "date du rdv"
    parameter_name = "filter"

    def lookups(self, request, model_admin):
        return [
            ('today', 'Today'),
            ('upcoming', 'Upcoming Appointments'),
            ('week', 'This Week'),
        ]

    def queryset(self, request, queryset):
        today = timezone.localdate()

        if self.value() == 'today':
            return queryset.filter(appointment_date__date=today)

        elif self.value() == 'upcoming':
            return queryset.filter(appointment_date__gt=timezone.now())

        elif self.value() == 'week':
            start = today - datetime.timedelta(days=today.weekday())
            end = start + datetime.timedelta(days=6)
            return queryset.filter(appointment_date__date__range=(start, end))

        return queryset


@admin.action(description="Make appointments confirmed")
def confirmed_appointments(modeladmin, request, queryset):
    queryset.update(status='confirmed')


@admin.action(description="Make appointments canceled")
def canceled_appointments(modeladmin, request, queryset):
    queryset.update(status='canceled')


@admin.register(Appointment)
class AppointmentAdminPerso(admin.ModelAdmin):

    actions = [confirmed_appointments, canceled_appointments]
    list_display = ('id', 'reason', 'status', 'duration_minutes',
                    'appointment_date', 'doctor', 'patient')
    list_filter = ('status', 'appointment_date', DateAppointmentFilter)
    list_editable = ('status',)
    search_fields = ('reason', 'status')
    list_per_page = 10
    
