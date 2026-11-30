import os, django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'GestionCabinetMedical.settings')
django.setup()

from AccountApp.models import User, Doctor, Patient, Speciality
from AppointmentApp.models import Appointement
from django.utils import timezone
import datetime

# Specialites
s1, _ = Speciality.objects.get_or_create(name='Cardiologie')
s2, _ = Speciality.objects.get_or_create(name='Dermatologie')
s3, _ = Speciality.objects.get_or_create(name='Pediatrie')
print('Specialites:', Speciality.objects.count())

# Docteur 1
if not User.objects.filter(username='dr_benali').exists():
    d1 = Doctor(username='dr_benali', first_name='Karim', last_name='Benali',
                email='benali@clinic.dz', licence_number='MED001', phone='05123456')
    d1.set_password('Doctor1234!')
    d1.save()
    d1.specialities.add(s1)
    print('Dr Benali cree')
else:
    print('Dr Benali existe deja')

# Docteur 2
if not User.objects.filter(username='dr_amrani').exists():
    d2 = Doctor(username='dr_amrani', first_name='Nadia', last_name='Amrani',
                email='amrani@clinic.dz', licence_number='MED002', phone='05654321')
    d2.set_password('Doctor1234!')
    d2.save()
    d2.specialities.add(s2)
    print('Dr Amrani cree')
else:
    print('Dr Amrani existe deja')

# Patient 1
if not User.objects.filter(username='patient_ali').exists():
    p1 = Patient(username='patient_ali', first_name='Ali', last_name='Mansouri',
                 email='ali@email.com', national_id='12345678', phone='06111111',
                 birth_date='1990-05-15')
    p1.set_password('Patient1234!')
    p1.save()
    print('Patient Ali cree')
else:
    print('Patient Ali existe deja')

# Patient 2
if not User.objects.filter(username='patient_sara').exists():
    p2 = Patient(username='patient_sara', first_name='Sara', last_name='Khaldi',
                 email='sara@email.com', national_id='87654321', phone='06222222',
                 birth_date='1985-03-22')
    p2.set_password('Patient1234!')
    p2.save()
    print('Patient Sara creee')
else:
    print('Patient Sara existe deja')

# Rendez-vous
d1 = Doctor.objects.get(username='dr_benali')
d2 = Doctor.objects.get(username='dr_amrani')
p1 = Patient.objects.get(username='patient_ali')
p2 = Patient.objects.get(username='patient_sara')

dt1 = timezone.make_aware(datetime.datetime(2026, 12, 10, 9, 0))
if not Appointement.objects.filter(doctor=d1, appointment_date=dt1).exists():
    Appointement.objects.create(
        reason='Consultation cardiaque', status='PENDING',
        appointment_date=dt1, duration_minutes=30, doctor=d1, patient=p1)
    print('RDV 1 cree')
else:
    print('RDV 1 existe deja')

dt2 = timezone.make_aware(datetime.datetime(2026, 12, 11, 14, 0))
if not Appointement.objects.filter(doctor=d2, appointment_date=dt2).exists():
    Appointement.objects.create(
        reason='Suivi dermatologique', status='CONFIRMED',
        appointment_date=dt2, duration_minutes=45, doctor=d2, patient=p2)
    print('RDV 2 cree')
else:
    print('RDV 2 existe deja')

print('\n--- BILAN ---')
print('Specialites :', Speciality.objects.count())
print('Doctors     :', Doctor.objects.count())
print('Patients    :', Patient.objects.count())
print('Appointments:', Appointement.objects.count())
