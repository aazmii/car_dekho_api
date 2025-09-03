from django.db import models
 
# Create your models here.
from django.db import models
class Showrooms(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=200)
    website = models.URLField(max_length=200, blank=True, null=True)
    # cars = models.ManyToManyField(models.Cars, related_name='showrooms')

    def __str__(self):
        return self.name
# Create your models here.
class Cars(models.Model): 
    name = models.CharField(max_length=100)
    description = models.TextField(max_length=200)
    active = models.BooleanField(default=False)
    chassisnumber = models.CharField(max_length = 100, blank = True, null = True)
    price = models.DecimalField(max_digits=9, decimal_places=2, blank = True, null = True)
    showroom = models.ForeignKey(Showrooms, on_delete = models.CASCADE, related_name= "Showrooms", null = True)
    def __str__(self):
        return self.name
    
