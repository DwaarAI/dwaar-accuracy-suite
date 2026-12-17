from wards.models import Admission


def admit(patient, ward):
    Admission.objects.create(patient=patient, ward=ward)
    print(f"Patient {patient.id} admitted to {ward.name}")
