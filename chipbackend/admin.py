from django.contrib import admin
from .models import *


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'email', 'subject', 'priority', 'created_at')
    search_fields = ('first_name', 'last_name', 'email', 'message')
    list_filter = ('subject', 'priority', 'created_at')


@admin.register(PetRegistration)
class PetRegistrationAdmin(admin.ModelAdmin):
    list_display = ('pet_name', 'full_name', 'email', 'microchip_number', 'pet_type', 'created_at')
    search_fields = ('pet_name', 'full_name', 'email', 'microchip_number')
    list_filter = ('pet_type', 'sex', 'created_at')


@admin.register(SuccessStory)
class SuccessStoryAdmin(admin.ModelAdmin):
    list_display = ('owner_name', 'pet_name', 'story_title', 'created_at')
    search_fields = ('owner_name', 'pet_name', 'story_title', 'story_content')
    list_filter = ('created_at',)


@admin.register(LostPetReport)
class LostPetReportAdmin(admin.ModelAdmin):
    list_display = ('pet_name', 'pet_type', 'owner_name', 'primary_phone', 'date_lost', 'created_at')
    search_fields = ('pet_name', 'owner_name', 'email', 'primary_phone', 'microchip_number')
    list_filter = ('pet_type', 'date_lost', 'created_at')


@admin.register(FoundPetReport)
class FoundPetReportAdmin(admin.ModelAdmin):
    list_display = ('pet_type', 'finder_name', 'phone_number', 'date_found', 'created_at')
    search_fields = ('pet_type', 'finder_name', 'phone_number', 'email', 'location_found')
    list_filter = ('pet_type', 'date_found', 'created_at')


@admin.register(VeterinaryClinicRegistration)
class VeterinaryClinicRegistrationAdmin(admin.ModelAdmin):
    list_display = ('clinic_name', 'contact_person', 'email', 'phone_number', 'city', 'country', 'created_at')
    search_fields = ('clinic_name', 'contact_person', 'email', 'phone_number', 'city', 'country')
    list_filter = ('country', 'city', 'emergency_24_7', 'created_at')