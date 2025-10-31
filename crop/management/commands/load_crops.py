# crop_management/management/commands/load_crops.py

import csv
from django.core.management.base import BaseCommand
from crop.models import CropRecommendation

class Command(BaseCommand):
    help = 'Load crop data from CSV file'

    def handle(self, *args, **kwargs):
        file_path = r"D:\agro_plus\agro_plus\crop.csv"
        with open(file_path, "r", encoding="utf-8") as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                CropRecommendation.objects.create(
           
                    nitrogen=row['Nitrogen'],
                    phosphorus=row['Phosphorus'],
                    potassium=row['Potassium'],
                    temperature=row['Temperature'],
                    humidity=row['Humidity'],
                    ph_value=row['pH_Value'],
                    rainfall=row['Rainfall'],
                    crop=row['Crop']
                )
        self.stdout.write(self.style.SUCCESS('Data loaded successfully'))