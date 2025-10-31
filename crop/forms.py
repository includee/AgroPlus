from django import forms

class CropPredictionForm(forms.Form):
    nitrogen = forms.FloatField(label='Nitrogen')
    phosphorus = forms.FloatField(label='Phosphorus')
    potassium = forms.FloatField(label='Potassium')
    temperature = forms.FloatField(label='Temperature')
    humidity = forms.FloatField(label='Humidity')
    ph_value = forms.FloatField(label='pH Value')
    rainfall = forms.FloatField(label='Rainfall')

# in soil the form is created in html file while in crop it is created using forms.py