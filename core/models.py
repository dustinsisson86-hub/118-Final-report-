from django.db import models

# Create your models here.
class Service(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    image = models.ImageField(upload_to='services/', blank=True, null=True)




    def __str__(self):
        return self.name

class Barber(models.Model):
    name = models.CharField(max_length=100)
    specialty = models.CharField(max_length=100)
    experience_years = models.IntegerField()
    bio = models.TextField()
    image = models.ImageField(upload_to='barbers/', blank=True, null=True)

    def __str__(self):
        return self.name
    
class Appointment(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    barber = models.ForeignKey(Barber, on_delete=models.SET_NULL, null=True)
    service = models.ForeignKey(Service, on_delete=models.SET_NULL, null=True)
    date = models.DateField()
    time = models.TimeField()

    def __str__(self):
        return f"{self.name} - {self.date} at {self.time}"
    
class SiteSettings(models.Model):
    site_name = models.CharField(max_length=100, default='Barber Shop')
    phone_number = models.CharField(max_length=20, default="(555) 123‑4567")
    address = models.CharField(max_length=255, default="123 Main St, City, State")



    class Meta:
        verbose_name = 'Site Setting'
        verbose_name_plural = 'Site Settings'

    def __str__(self):
        return "Site Settings"
    
class BarberGallery(models.Model):
    barber = models.ForeignKey(Barber, on_delete=models.CASCADE, related_name='gallery')
    image = models.ImageField(upload_to='barber_gallery/')
    caption = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return f"{self.barber.name} - Gallery Image"


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Message from {self.name}"
    

    
    

