# crop_management/urls.py

from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from .views import crop_prediction_view
import os
urlpatterns = [
    path('', views.home, name='home'),  # Uncomment for home page URL
    path('predict_crop/', views.predict_crop, name='predict_crop'),
]
if settings.DEBUG:
    urlpatterns += static('/crop_images/', document_root=os.path.join(settings.BASE_DIR, 'crop_images'))