from django.db import models


class ContactMessage(models.Model):
    PRIORITY_CHOICES = [
        ('high', 'High'),
        ('medium', 'Medium'),
        ('low', 'Low'),
    ]

    SUBJECT_CHOICES = [
        ('lost_pet_report', 'Lost Pet Report'),
        ('found_pet_report', 'Found Pet Report'),
        ('microchip_registration', 'Microchip Registration'),
        ('general_inquiry', 'General Inquiry'),
    ]

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=30, blank=True, null=True)
    subject = models.CharField(max_length=50, choices=SUBJECT_CHOICES)
    priority = models.CharField(max_length=20, choices=PRIORITY_CHOICES)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name} - {self.subject}"


class PetRegistration(models.Model):
    PET_TYPE_CHOICES = [
        ('dog', 'Dog'),
        ('cat', 'Cat'),
        ('bird', 'Bird'),
        ('other', 'Other'),
    ]

    SEX_CHOICES = [
        ('male', 'Male'),
        ('female', 'Female'),
    ]

    full_name = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=255)
    phone_number = models.CharField(max_length=30)
    street_address = models.CharField(max_length=255)
    city = models.CharField(max_length=100)
    country = models.CharField(max_length=100)

    microchip_number = models.CharField(max_length=100, unique=True)
    pet_name = models.CharField(max_length=100)
    pet_type = models.CharField(max_length=20, choices=PET_TYPE_CHOICES)
    breed = models.CharField(max_length=100)
    sex = models.CharField(max_length=10, choices=SEX_CHOICES)
    primary_color = models.CharField(max_length=100)

    agree_terms = models.BooleanField(default=False)
    confirm_accuracy = models.BooleanField(default=False)
    confirm_ownership = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.pet_name} - {self.full_name}"
    


class SuccessStory(models.Model):
    owner_name = models.CharField(max_length=150)
    pet_name = models.CharField(max_length=100)
    story_title = models.CharField(max_length=200)
    story_content = models.TextField()
    photo = models.ImageField(upload_to='success_stories/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.pet_name} - {self.owner_name}"


class LostPetReport(models.Model):
    pet_name = models.CharField(max_length=100)
    pet_type = models.CharField(max_length=50)
    breed = models.CharField(max_length=100, blank=True, null=True)
    color = models.CharField(max_length=100, blank=True, null=True)
    size = models.CharField(max_length=50, blank=True, null=True)
    microchip_number = models.CharField(max_length=100, blank=True, null=True)

    date_lost = models.DateField()
    time_lost = models.TimeField(blank=True, null=True)
    last_seen_location = models.CharField(max_length=255)
    loss_details = models.TextField(blank=True, null=True)

    owner_name = models.CharField(max_length=150)
    email = models.EmailField()
    primary_phone = models.CharField(max_length=30)
    alternate_phone = models.CharField(max_length=30, blank=True, null=True)

    pet_photo = models.ImageField(upload_to='lost_pets/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Lost: {self.pet_name} - {self.owner_name}"


class FoundPetReport(models.Model):
    pet_type = models.CharField(max_length=50)
    approximate_size = models.CharField(max_length=50)
    color_markings = models.TextField(blank=True, null=True)
    additional_description = models.TextField(blank=True, null=True)

    date_found = models.DateField()
    time_found = models.TimeField(blank=True, null=True)
    location_found = models.CharField(max_length=255)

    pet_photo = models.ImageField(upload_to='found_pets/')
    finder_name = models.CharField(max_length=150)
    phone_number = models.CharField(max_length=30)
    email = models.EmailField(blank=True, null=True)
    pet_current_location = models.CharField(max_length=150)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Found: {self.pet_type} - {self.finder_name}"



class VeterinaryClinicRegistration(models.Model):
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=255)

    clinic_name = models.CharField(max_length=200)
    contact_person = models.CharField(max_length=150)
    phone_number = models.CharField(max_length=30)
    veterinary_license_number = models.CharField(max_length=100, blank=True, null=True)
    website = models.URLField(blank=True, null=True)
    years_in_practice = models.PositiveIntegerField(default=0)

    street_address = models.CharField(max_length=255)
    city = models.CharField(max_length=100)
    state_province = models.CharField(max_length=100, blank=True, null=True)
    country = models.CharField(max_length=100)
    postal_code = models.CharField(max_length=30, blank=True, null=True)
    google_maps_url = models.URLField()

    hours_of_operation = models.TextField()
    emergency_24_7 = models.BooleanField(default=False)

    microchip_implantation_services = models.BooleanField(default=False)
    microchip_scanners_available = models.BooleanField(default=False)
    scanner_types_brands = models.CharField(max_length=255, blank=True, null=True)
    additional_services_offered = models.TextField(blank=True, null=True)
    specializations = models.TextField(blank=True, null=True)

    agree_terms = models.BooleanField(default=False)
    certify_information = models.BooleanField(default=False)
    confirm_licensed_professional = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.clinic_name