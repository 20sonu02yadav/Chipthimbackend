from rest_framework import serializers
from .models import *

from .models import SuccessStory
class ContactMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactMessage
        fields = '__all__'

    def validate_first_name(self, value):
        if not value.strip():
            raise serializers.ValidationError("First name is required.")
        return value

    def validate_last_name(self, value):
        if not value.strip():
            raise serializers.ValidationError("Last name is required.")
        return value

    def validate_message(self, value):
        if not value.strip():
            raise serializers.ValidationError("Message is required.")
        return value


class PetRegistrationSerializer(serializers.ModelSerializer):
    confirm_password = serializers.CharField(write_only=True)

    class Meta:
        model = PetRegistration
        fields = [
            'id',
            'full_name',
            'email',
            'password',
            'confirm_password',
            'phone_number',
            'street_address',
            'city',
            'country',
            'microchip_number',
            'pet_name',
            'pet_type',
            'breed',
            'sex',
            'primary_color',
            'agree_terms',
            'confirm_accuracy',
            'confirm_ownership',
            'created_at',
        ]
        extra_kwargs = {
            'password': {'write_only': True}
        }

    def validate(self, attrs):
        if attrs['password'] != attrs['confirm_password']:
            raise serializers.ValidationError({"confirm_password": "Passwords do not match."})

        if not attrs.get('agree_terms'):
            raise serializers.ValidationError({"agree_terms": "You must agree to the Terms of Service and Privacy Policy."})

        if not attrs.get('confirm_accuracy'):
            raise serializers.ValidationError({"confirm_accuracy": "Please confirm the information is accurate."})

        if not attrs.get('confirm_ownership'):
            raise serializers.ValidationError({"confirm_ownership": "Please confirm you are the legal owner."})

        return attrs

    def create(self, validated_data):
        validated_data.pop('confirm_password')
        return PetRegistration.objects.create(**validated_data)
    

    

class SuccessStorySerializer(serializers.ModelSerializer):
    class Meta:
        model = SuccessStory
        fields = '__all__'

    def validate_owner_name(self, value):
        if not value.strip():
            raise serializers.ValidationError("Your name is required.")
        return value

    def validate_pet_name(self, value):
        if not value.strip():
            raise serializers.ValidationError("Pet name is required.")
        return value

    def validate_story_title(self, value):
        if not value.strip():
            raise serializers.ValidationError("Story title is required.")
        return value

    def validate_story_content(self, value):
        if not value.strip():
            raise serializers.ValidationError("Story content is required.")
        return value


class LostPetReportSerializer(serializers.ModelSerializer):
    class Meta:
        model = LostPetReport
        fields = '__all__'

    def validate_pet_name(self, value):
        if not value.strip():
            raise serializers.ValidationError("Pet name is required.")
        return value

    def validate_pet_type(self, value):
        if not value.strip():
            raise serializers.ValidationError("Pet type is required.")
        return value

    def validate_last_seen_location(self, value):
        if not value.strip():
            raise serializers.ValidationError("Last seen location is required.")
        return value

    def validate_owner_name(self, value):
        if not value.strip():
            raise serializers.ValidationError("Owner name is required.")
        return value

    def validate_email(self, value):
        if not value.strip():
            raise serializers.ValidationError("Email is required.")
        return value

    def validate_primary_phone(self, value):
        if not value.strip():
            raise serializers.ValidationError("Primary phone number is required.")
        return value


class FoundPetReportSerializer(serializers.ModelSerializer):
    class Meta:
        model = FoundPetReport
        fields = '__all__'

    def validate_pet_type(self, value):
        if not value.strip():
            raise serializers.ValidationError("Pet type is required.")
        return value

    def validate_approximate_size(self, value):
        if not value.strip():
            raise serializers.ValidationError("Approximate size is required.")
        return value

    def validate_location_found(self, value):
        if not value.strip():
            raise serializers.ValidationError("Location found is required.")
        return value

    def validate_finder_name(self, value):
        if not value.strip():
            raise serializers.ValidationError("Your name is required.")
        return value

    def validate_phone_number(self, value):
        if not value.strip():
            raise serializers.ValidationError("Phone number is required.")
        return value

    def validate_pet_current_location(self, value):
        if not value.strip():
            raise serializers.ValidationError("Please specify where the pet is now.")
        return value
    

class VeterinaryClinicRegistrationSerializer(serializers.ModelSerializer):
    confirm_password = serializers.CharField(write_only=True)

    class Meta:
        model = VeterinaryClinicRegistration
        fields = [
            'id',
            'email',
            'password',
            'confirm_password',
            'clinic_name',
            'contact_person',
            'phone_number',
            'veterinary_license_number',
            'website',
            'years_in_practice',
            'street_address',
            'city',
            'state_province',
            'country',
            'postal_code',
            'google_maps_url',
            'hours_of_operation',
            'emergency_24_7',
            'microchip_implantation_services',
            'microchip_scanners_available',
            'scanner_types_brands',
            'additional_services_offered',
            'specializations',
            'agree_terms',
            'certify_information',
            'confirm_licensed_professional',
            'created_at',
        ]
        extra_kwargs = {
            'password': {'write_only': True}
        }

    def validate(self, attrs):
        if attrs['password'] != attrs['confirm_password']:
            raise serializers.ValidationError({"confirm_password": "Passwords do not match."})

        if not attrs.get('agree_terms'):
            raise serializers.ValidationError({"agree_terms": "You must agree to the Terms of Service and Privacy Policy."})

        if not attrs.get('certify_information'):
            raise serializers.ValidationError({"certify_information": "Please certify that all information provided is accurate."})

        if not attrs.get('confirm_licensed_professional'):
            raise serializers.ValidationError({"confirm_licensed_professional": "Please confirm that you are a licensed veterinary professional."})

        return attrs

    def create(self, validated_data):
        validated_data.pop('confirm_password')
        return VeterinaryClinicRegistration.objects.create(**validated_data)