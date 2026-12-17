from wards.models import Admission


def admit(patient, ward):
    Admission.objects.create(patient=patient, ward=ward)
    print(f"Patient {patient.first_name} {patient.last_name} admitted to {ward.name}")
