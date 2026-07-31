from django.db import models

class FuelStation(models.Model):
    name = models.CharField(max_length=100)
    latitude = models.FloatField()
    longitude = models.FloatField()
    price = models.FloatField()

    def __str__(self):
        return f"{self.name} - ${self.price}"
