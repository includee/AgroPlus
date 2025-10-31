from django.conf import settings
from django.shortcuts import render
from .models import CropRecommendation
from .forms import CropPredictionForm
import joblib
import os
def home(request):
    return render(request,'home.html')
def crop_list(request):
    crops = CropRecommendation.objects.all()
    return render(request, 'crop_list.html', {'crops': crops})


def predict_crop(request):
    form = CropPredictionForm(request.POST or None)
    crop_prediction = None

    if request.method == 'POST' and form.is_valid():
        # Load the trained model from the file
        # model_path = os.path.join(os.path.dirname(__file__), 'crop_recommendation_model.pkl')
        model = joblib.load(r"D:\agro_plus\agro_plus\crop\mlmodels\crop_model.pkl")
        
        # Get the input data from the form
        input_data = [
            form.cleaned_data['nitrogen'],
            form.cleaned_data['phosphorus'],
            form.cleaned_data['potassium'],
            form.cleaned_data['temperature'],
            form.cleaned_data['humidity'],
            form.cleaned_data['ph_value'],
            form.cleaned_data['rainfall']
        ]

        # Make a prediction
        crop_prediction = model.predict([input_data])[0]

    return render(request, 'predict_crop.html', {'form': form, 'crop_prediction': crop_prediction})

def crop_prediction_view(request):
    crop_prediction = None
    crop_image_url = None
    
    if request.method == 'POST':
        # Your logic to determine crop_prediction goes here
        crop_prediction = ...  # Get the predicted crop name

        # Construct the image URL based on the predicted crop
        if crop_prediction:
            crop_image_url = f'/crop_images/{crop_prediction}.jpeg'


    return render(request, 'predict_crop.html', {
        'crop_prediction': crop_prediction,
        'crop_image_url': crop_image_url,
    })