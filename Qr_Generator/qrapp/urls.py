from . import views
from django.urls import path

urlpatterns = [
    path('',views.generate_qr, name='generate_qr_code'),
]
