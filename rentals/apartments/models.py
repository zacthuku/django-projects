from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    is_landlord = models.BooleanField(default=False)
    is_tenant = models.BooleanField(default=True)
    profile_photo = models.ImageField(upload_to='profile_photos/', blank=True, null=True)

    def __str__(self):
        return self.username

class Apartment(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    address = models.CharField(max_length=300)
    total_rent = models.DecimalField(max_digits=10, decimal_places=2)
    available_from = models.DateField()
    no_of_apartments = models.IntegerField(default=1)
    image = models.ImageField(upload_to='apartment_images/', null=True, blank=True)
    caretaker_name = models.CharField(max_length=100, null=True, blank=True)
    caretaker_contact = models.CharField(max_length=15, null=True, blank=True)

    def __str__(self):
        return self.title
class Room(models.Model):
    tenant_name = models.CharField(max_length=250)
    room_no = models.CharField(max_length=10)
    apartment = models.ForeignKey(Apartment, related_name='rooms', on_delete=models.CASCADE)
    room_type = models.CharField(max_length=100)
    size_sq_ft = models.IntegerField()
    is_furnished = models.BooleanField(default=False)
    rent = models.DecimalField(max_digits=10, decimal_places=2)
    availability_status = models.BooleanField(default=True)
    paid_rent = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    balance_due = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    last_maintenance_date = models.DateField(null=True, blank=True)
    



    def __str__(self):
        return f"{self.room_type} in {self.apartment.title}"
class Comment(models.Model):
    room_no =models.ForeignKey(Room, on_delete=models.CASCADE)
    comment =models.CharField(max_length=1000)
