from django.db import models

class Service(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)

    def __str__(self):
        return self.name

class Branch(models.Model):
    name = models.CharField(max_length=200)
    address = models.CharField(max_length=300, blank=True)
    director = models.CharField(max_length=200, blank=True)
    phone = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return self.name

class Doctor(models.Model):
    GENDER_CHOICES = (
        ("Мужской", "Мужской"),
        ("Женский", "Женский"),
    )

    full_name = models.CharField(max_length=200)        # ФИО
    date_of_birth = models.DateField(null=True, blank=True)  # Дата рождения
    email = models.EmailField(blank=True)               # Email
    tags = models.CharField(max_length=200, blank=True) # Теги
    address = models.CharField(max_length=300, blank=True)   # Адрес
    phone = models.CharField(max_length=50, blank=True)       # Телефон
    gender = models.CharField(max_length=20, choices=GENDER_CHOICES, blank=True)

    def __str__(self):
        return self.full_name


class Patient(models.Model):
    full_name = models.CharField(max_length=200)
    phone = models.CharField(max_length=50, blank=True)
    address = models.CharField(max_length=300, blank=True)
    date_of_birth = models.DateField(null=True, blank=True)
    gender = models.CharField(max_length=20, blank=True)
    complaints = models.TextField(blank=True)
    service = models.ForeignKey(Service, on_delete=models.SET_NULL, null=True, blank=True)
    doctor = models.ForeignKey(Doctor, on_delete=models.SET_NULL, null=True, blank=True)
    appointment_date = models.DateField(null=True, blank=True)
    appointment_time = models.TimeField(null=True, blank=True)

    def __str__(self):
        return self.full_name
