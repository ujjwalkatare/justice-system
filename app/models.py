from django.db import models
from django.contrib.auth.models import User


# Citizen Registration Model
class Citizen(models.Model):

    user = models.OneToOneField(User, on_delete=models.CASCADE)

    full_name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=15)

    address = models.TextField()

    aadhaar_number = models.CharField(max_length=12)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name



# Lawyer Registration Model
class Lawyer(models.Model):

    user = models.OneToOneField(User, on_delete=models.CASCADE)

    full_name = models.CharField(max_length=200)

    email = models.EmailField()

    phone = models.CharField(max_length=15)

    specialization = models.CharField(max_length=200)

    bar_council_id = models.CharField(max_length=50)

    experience_years = models.IntegerField()

    office_address = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name
    
class Case(models.Model):

    lawyer = models.ForeignKey(User, on_delete=models.CASCADE)

    case_title = models.CharField(max_length=200)
    case_type = models.CharField(max_length=100)

    accused_name = models.CharField(max_length=200)
    victim_name = models.CharField(max_length=200)

    description = models.TextField()

    case_date = models.DateField()

    # ✅ NEW FIELD (STORE AI RESULT)
    ai_result = models.TextField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.case_title1
# Police Registration Model
class Police(models.Model):

    user = models.OneToOneField(User, on_delete=models.CASCADE)

    full_name = models.CharField(max_length=200)

    email = models.EmailField()

    phone = models.CharField(max_length=15)

    # 🏢 Official Police Details
    station_name = models.CharField(max_length=255)

    station_code = models.CharField(max_length=50)

    rank = models.CharField(max_length=100)   # Inspector, SI, etc.

    badge_number = models.CharField(max_length=100, unique=True)

    station_address = models.TextField()

    # 📄 Optional Verification
    id_proof = models.FileField(upload_to='police_ids/', null=True, blank=True)

    is_verified = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name

# Steganography Expert Model
class StegoExpert(models.Model):

    user = models.OneToOneField(User, on_delete=models.CASCADE)

    full_name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=15)

    address = models.TextField()

    experience_years = models.IntegerField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name
    
from django.db import models
from django.contrib.auth.models import User

class Case(models.Model):

    CASE_TYPE_CHOICES = [
        ("Criminal Case", "Criminal Case"),
        ("Civil Case", "Civil Case"),
        ("Cyber Crime", "Cyber Crime"),
        ("Property Dispute", "Property Dispute"),
        ("Family Case", "Family Case"),
    ]

    STATUS_CHOICES = [
        ("Pending", "Pending"),
        ("Approved", "Approved"),
    ]

    # 👤 Assigned Lawyer (optional)
    lawyer = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)

    # 📄 Basic Info
    case_title = models.CharField(max_length=200)
    case_type = models.CharField(max_length=50, choices=CASE_TYPE_CHOICES)

    accused_name = models.CharField(max_length=200)
    victim_name = models.CharField(max_length=200)

    description = models.TextField()
    case_date = models.DateField()

    # ⚖️ Jury Opinion (optional)
    jury_options = models.TextField(null=True, blank=True)

    # 📊 Case Status
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="Pending"
    )

    # 📂 Evidence
    evidence_file = models.FileField(upload_to='evidence/', blank=True, null=True)
    evidence_name = models.CharField(max_length=200, blank=True, null=True)

    # ✅ NEW OPTIONAL SECOND EVIDENCE
    evidence_file_2 = models.FileField(upload_to='evidence/', blank=True, null=True)
    evidence_name_2 = models.CharField(max_length=200, blank=True, null=True)

    # 🤖 AI Result (optional)
    ai_result = models.TextField(null=True, blank=True)

    # ⏱️ Tracking
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)   # 🔥 NEW (very useful)

    def __str__(self):
        return self.case_title