from django.http import JsonResponse
from django.views import View
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
import json
from .models import Doctor, Patient, Appointment


@method_decorator(csrf_exempt, name='dispatch')
class DoctorAPI(View):
    def get(self, request):
        doctors = list(Doctor.objects.values())
        return JsonResponse(doctors, safe=False)

    def post(self, request):
        data = json.loads(request.body)
        doctor = Doctor.objects.create(
            name=data['name'],
            specialization=data['specialization']
        )
        return JsonResponse({"message": "Doctor Added", "id": doctor.id})


@method_decorator(csrf_exempt, name='dispatch')
class PatientAPI(View):
    def get(self, request):
        patients = list(Patient.objects.values())
        return JsonResponse(patients, safe=False)

    def post(self, request):
        data = json.loads(request.body)
        patient = Patient.objects.create(
            name=data['name'],
            age=data['age'],
            mobile=data['mobile']
        )
        return JsonResponse({"message": "Patient Added", "id": patient.id})


@method_decorator(csrf_exempt, name='dispatch')
class AppointmentAPI(View):
    def get(self, request):
        appointments = list(Appointment.objects.values())
        return JsonResponse(appointments, safe=False)

    def post(self, request):
        data = json.loads(request.body)
        appointment = Appointment.objects.create(
            doctor_id=data['doctor_id'],
            patient_id=data['patient_id'],
            date=data['date'],
            time=data['time'],
            status="Booked"
        )
        return JsonResponse({"message": "Appointment Booked", "id": appointment.id})

    def put(self, request):
    data = json.loads(request.body.decode('utf-8'))
    try:
        appointment = Appointment.objects.get(id=data['id'])
    except Appointment.DoesNotExist:
        return JsonResponse({"error": "Appointment with this ID does not exist"}, status=404)

    appointment.doctor_id = data['doctor_id']
    appointment.patient_id = data['patient_id']
    appointment.date = data['date']
    appointment.time = data['time']
    appointment.status = data['status']
    appointment.save()

    return JsonResponse({"message": "Appointment Updated"})


    def delete(self, request):
        data = json.loads(request.body)
        Appointment.objects.get(id=data['id']).delete()
        return JsonResponse({"message": "Appointment Cancelled"})


# Create your views here.
