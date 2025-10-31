# crop_management/models.py

from django.db import models

class CropRecommendation(models.Model):
    nitrogen = models.FloatField()  # Nitrogen content in the soil
    phosphorus = models.FloatField()  # Phosphorus content in the soil
    potassium = models.FloatField()  # Potassium content in the soil
    temperature = models.FloatField()  # Temperature (in °C)
    humidity = models.FloatField()  # Humidity (%)
    ph_value = models.FloatField()  # pH level of the soil
    rainfall = models.FloatField()  # Rainfall (in mm)
    crop = models.CharField(max_length=50)  # Recommended crop

    def __str__(self):
        return f"{self.crop} (N: {self.nitrogen}, P: {self.phosphorus}, K: {self.potassium})"
