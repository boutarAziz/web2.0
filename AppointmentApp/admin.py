from datetime import timedelta
from django.contrib import admin
from django.utils import timezone
from django.utils.html import format_html
from AppointmentApp.models import Appointement


# ─── Filtre personnalisé par date ────────────────────────────────────────────

class DateAppointementFilter(admin.SimpleListFilter):
    title = 'Date du rendez-vous'
    parameter_name = 'date_filter'

    def lookups(self, request, model_admin):
        return [
            ('today', "Aujourd'hui"),
            ('upcoming', 'À venir'),
            ('past', 'Passés'),
            ('week', 'Cette semaine'),
        ]

    def queryset(self, request, queryset):
        today = timezone.localdate()
        if self.value() == 'today':
            return queryset.filter(appointment_date__date=today)
        if self.value() == 'upcoming':
            return queryset.filter(appointment_date__gte=timezone.now())
        if self.value() == 'past':
            return queryset.filter(appointment_date__lt=timezone.now())
        if self.value() == 'week':
            start = today - timedelta(days=today.weekday())
            end = start + timedelta(days=6)
            return queryset.filter(appointment_date__date__range=(start, end))
        return queryset


# ─── Actions groupées ────────────────────────────────────────────────────────

@admin.action(description="Marquer les RDV sélectionnés comme CONFIRMÉS")
def make_confirmed(modeladmin, request, queryset):
    updated = queryset.update(status='CONFIRMED')
    modeladmin.message_user(request, f"{updated} rendez-vous ont été confirmés.")


@admin.action(description="Marquer les RDV sélectionnés comme EN ATTENTE")
def make_pending(modeladmin, request, queryset):
    updated = queryset.update(status='PENDING')
    modeladmin.message_user(request, f"{updated} rendez-vous ont été mis en attente.")


@admin.action(description="Marquer les RDV sélectionnés comme ANNULÉS")
def make_cancelled(modeladmin, request, queryset):
    updated = queryset.update(status='CANCELLED')
    modeladmin.message_user(request, f"{updated} rendez-vous ont été annulés.")


# ─── 5. Modèle Appointement ──────────────────────────────────────────────────

@admin.register(Appointement)
class AppointementAdminPers(admin.ModelAdmin):
    actions = [make_confirmed, make_pending, make_cancelled]
    list_display = (
        'appointment_date',
        'doctor',
        'patient',
        'status_badge',
        'duration_minutes',
        'reason_short',
        'has_prescription',
    )
    list_filter = (
        'status',
        DateAppointementFilter,
        'doctor',
        'appointment_date',
    )
    list_editable = ()
    search_fields = (
        'reason',
        'doctor__username',
        'doctor__first_name',
        'doctor__last_name',
        'patient__username',
        'patient__first_name',
        'patient__last_name',
        'patient__national_id',
    )
    autocomplete_fields = ('doctor', 'patient')
    date_hierarchy = 'appointment_date'
    ordering = ('-appointment_date',)
    list_per_page = 10

    readonly_fields = ('created_at', 'updated_at')

    fieldsets = (
        ('Détails du Rendez-vous', {
            'fields': ('status', 'appointment_date', 'duration_minutes', 'reason')
        }),
        ('Acteurs', {
            'fields': ('doctor', 'patient')
        }),
        ('Document Médical', {
            'fields': ('prescription',),
            'classes': ('collapse',),
        }),
        ('Traçabilité', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',),
        }),
    )

    @admin.display(description="Statut", ordering="status")
    def status_badge(self, obj):
        colors = {
            'CONFIRMED': ('#28a745', '#ffffff'),  # Vert
            'PENDING':   ('#ffc107', '#212529'),  # Jaune / Noir
            'CANCELLED': ('#dc3545', '#ffffff'),  # Rouge
        }
        bg, fg = colors.get(obj.status, ('#6c757d', '#ffffff'))
        label = dict(Appointement.Status.choices).get(obj.status, obj.status)
        return format_html(
            '<span style="background-color: {}; color: {}; padding: 3px 8px; '
            'border-radius: 4px; font-weight: 600; font-size: 11px;">{}</span>',
            bg, fg, label
        )

    @admin.display(description="Motif")
    def reason_short(self, obj):
        if len(obj.reason) > 35:
            return f"{obj.reason[:35]}..."
        return obj.reason

    @admin.display(description="Ordonnance", boolean=True)
    def has_prescription(self, obj):
        return bool(obj.prescription)
