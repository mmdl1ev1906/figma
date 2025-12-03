from django.contrib import admin
from .models import Service, Branch, Doctor, Patient

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('name','price')

@admin.register(Branch)
class BranchAdmin(admin.ModelAdmin):
    list_display = ('name','address','director')

class DoctorAdmin(admin.ModelAdmin):
    list_display = ['name', 'get_specialty', 'get_branch']

    def get_specialty(self, obj):
        # верни то, что хочешь показать
        return obj.specialty.name  # если specialty — это связь с другой моделью

    get_specialty.short_description = 'Specialty'

    def get_branch(self, obj):
        return obj.branch.name

    get_branch.short_description = 'Branch'

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('full_name','phone','appointment_date','doctor')
