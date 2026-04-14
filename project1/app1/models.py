from django.db import models

# Create your models here.
class Car(models.Model):
    id= models.IntegerField(primary_key=True)
    cname=models.CharField(max_length=100)
    company=models.CharField(max_length=100)
    transmission=models.CharField(max_length=100)
    fueltype=models.CharField(max_length=100)
    price=models.IntegerField()

    def __str__(self):
        return self.cname
    