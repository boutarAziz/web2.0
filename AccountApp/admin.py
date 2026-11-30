from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.utils import timezone
from AppointmentApp.models import Appointement
from AccountApp.models import User, Patient, Doctor, Speciality


# ─── Titres de l'interface d'administration ──────────────────────────────────
admin.site.site_header = "Cabinet Médical - Administration"
admin.site.site_title = "Cabinet Médical Admin"
admin.site.index_title = "Gestion du Cabinet Médical"


# ─── Inlines pour les rendez-vous ────────────────────────────────────────────

class DoctorAppointementInline(admin.TabularInline):
    model = Appointement
    fk_name = "doctor"
    extra = 0
    fields = ('appointment_date', 'patient', 'status', 'duration_minutes', 'reason')
    readonly_fields = ('created_at', 'updated_at')
    ordering = ('-appointment_date',)
    show_change_link = True


class PatientAppointementInline(admin.TabularInline):
    model = Appointement
    fk_name = "patient"
    extra = 0
    fields = ('appointment_date', 'doctor', 'status', 'duration_minutes', 'reason')
    readonly_fields = ('created_at', 'updated_at')
    ordering = ('-appointment_date',)
    show_change_link = True


# ─── 1. Modèle User ──────────────────────────────────────────────────────────

@admin.register(User)
class UserAdminPers(UserAdmin):
    list_display = ('username', 'email', 'first_name', 'last_name', 'is_staff', 'is_active')
    list_filter = ('is_staff', 'is_active', 'is_superuser')
    search_fields = ('username', 'email', 'first_name', 'last_name')
    ordering = ('username',)
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Informations personnelles', {
            'fields': ('email', 'first_name', 'last_name')
        }),
    )


# ─── 2. Modèle Speciality ────────────────────────────────────────────────────

@admin.register(Speciality)
class SpecialityAdminPers(admin.ModelAdmin):
    list_display = ('name', 'doctors_count', 'created_at', 'update_at')
    search_fields = ('name',)
    ordering = ('name',)
    readonly_fields = ('created_at', 'update_at')

    @admin.display(description="Nombre de médecins")
    def doctors_count(self, obj):
        return obj.doctors.count()


# ─── 3. Modèle Doctor ────────────────────────────────────────────────────────

@admin.register(Doctor)
class DoctorAdminPers(admin.ModelAdmin):
    inlines = [DoctorAppointementInline]
    list_display = (
        'username',
        'get_full_name',
        'licence_number',
        'phone',
        'display_specialities',
        'appointments_count'
    )
    list_filter = ('specialities', 'created_at')
    search_fields = ('username', 'first_name', 'last_name', 'licence_number', 'phone', 'email')
    filter_horizontal = ('specialities',)
    ordering = ('last_name', 'first_name')
    readonly_fields = ('created_at', 'update_at')
    fieldsets = (
        ('Identité & Connexion', {
            'fields': ('username', 'password', 'first_name', 'last_name', 'email')
        }),
        ('Informations professionnelles', {
            'fields': ('licence_number', 'phone', 'specialities')
        }),
        ('Dates du profil', {
            'fields': ('created_at', 'update_at'),
            'classes': ('collapse',),
        }),
        ('Permissions & Statut', {
            'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions'),
            'classes': ('collapse',),
        }),
    )

    @admin.display(description="Spécialités")
    def display_specialities(self, obj):
        specs = obj.specialities.all()
        return ", ".join([s.name for s in specs]) if specs else "-"

    @admin.display(description="Rendez-vous")
    def appointments_count(self, obj):
        return obj.appointments.count()

    def save_model(self, request, obj, form, change):
        if not change and obj.password:
            obj.set_password(obj.password)
        super().save_model(request, obj, form, change)


# ─── 4. Modèle Patient ───────────────────────────────────────────────────────

@admin.register(Patient)
class PatientAdminPers(admin.ModelAdmin):
    inlines = [PatientAppointementInline]
    list_display = (
        'username',
        'get_full_name',
        'national_id',
        'phone',
        'birth_date',
        'age',
        'appointments_count'
    )
    list_filter = ('birth_date', 'created_at')
    search_fields = ('username', 'first_name', 'last_name', 'national_id', 'phone', 'email')
    ordering = ('last_name', 'first_name')
    readonly_fields = ('created_at', 'update_at')
    fieldsets = (
        ('Identité & Connexion', {
            'fields': ('username', 'password', 'first_name', 'last_name', 'email')
        }),
        ('Informations patient', {
            'fields': ('national_id', 'phone', 'birth_date')
        }),
        ('Dates du profil', {
            'fields': ('created_at', 'update_at'),
            'classes': ('collapse',),
        }),
        ('Permissions & Statut', {
            'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions'),
            'classes': ('collapse',),
        }),
    )

    @admin.display(description="Âge")
    def age(self, obj):
        if not obj.birth_date:
            return "-"
        today = timezone.localdate()
        return today.year - obj.birth_date.year - (
            (today.month, today.day) < (obj.birth_date.month, obj.birth_date.day)
        )

    @admin.display(description="Rendez-vous")
    def appointments_count(self, obj):
        return obj.appointments.count()

    def save_model(self, request, obj, form, change):
        if not change and obj.password:
            obj.set_password(obj.password)
        super().save_model(request, obj, form, change)
