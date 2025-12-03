from rest_framework import serializers
from .models import Service, Branch, Doctor, Patient

class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = '__all__'

class BranchSerializer(serializers.ModelSerializer):
    class Meta:
        model = Branch
        fields = '__all__'

class DoctorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Doctor
        fields = [
            'id',
            'full_name',
            'date_of_birth',
            'email',
            'tags',
            'address',
            'phone',
            'gender',
        ]


class PatientSerializer(serializers.ModelSerializer):
    doctor = DoctorSerializer(read_only=True)
    doctor_id = serializers.PrimaryKeyRelatedField(write_only=True, queryset=Doctor.objects.all(), source='doctor', required=False, allow_null=True)
    service = ServiceSerializer(read_only=True)
    service_id = serializers.PrimaryKeyRelatedField(write_only=True, queryset=Service.objects.all(), source='service', required=False, allow_null=True)

    class Meta:
        model = Patient
        fields = ['id','full_name','phone','address','date_of_birth','gender','complaints','service','service_id','doctor','doctor_id','appointment_date','appointment_time']
