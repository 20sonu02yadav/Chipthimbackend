from django.urls import path
from .views import *

urlpatterns = [
    path('contact/', ContactMessageCreateView.as_view(), name='contact-message'),
    path('register-pet/', PetRegistrationCreateView.as_view(), name='register-pet'),
    path('success-story/', SuccessStoryCreateView.as_view(), name='success-story'),
    path('lost-pet/', LostPetReportCreateView.as_view(), name='lost-pet'),
    path('found-pet/', FoundPetReportCreateView.as_view(), name='found-pet'),
    path('veterinary-register/', VeterinaryClinicRegistrationCreateView.as_view(), name='veterinary-register'),
]