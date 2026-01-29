from django.db import models

BLOOD_TYPE_CHOICES = [
    ('O+', 'O+'), ('O-', 'O-'), ('A+', 'A+'), ('A-', 'A-'),
    ('B+', 'B+'), ('B-', 'B-'), ('AB+', 'AB+'), ('AB-', 'AB-'),
]

class Donor(models.Model):
    full_name = models.CharField(max_length=200)
    email = models.EmailField(blank=True, null=True)
    phone = models.CharField(max_length=30)
    age = models.PositiveSmallIntegerField(blank=True, null=True)
    blood_type = models.CharField(max_length=3, choices=BLOOD_TYPE_CHOICES, blank=True, null=True)
    last_donation_date = models.DateField(blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name} ({self.blood_type or 'N/A'})"

    class Meta:
        ordering = ['-created_at']


class BloodInventory(models.Model):
    blood_type = models.CharField(max_length=3, choices=BLOOD_TYPE_CHOICES, unique=True)
    total_units = models.IntegerField(default=0)
    available_units = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.blood_type} - {self.available_units} units available"

    class Meta:
        ordering = ['blood_type']
        verbose_name_plural = 'Blood Inventory'


class Donation(models.Model):
    STATUS_CHOICES = [
        ('scheduled', 'Scheduled'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]
    
    donor = models.ForeignKey(Donor, null=True, blank=True, on_delete=models.SET_NULL, related_name='donations')
    blood_type = models.CharField(max_length=3, choices=BLOOD_TYPE_CHOICES)
    amount_units = models.PositiveIntegerField(default=1)
    donation_date = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='completed')
    notes = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Donation {self.amount_units}u {self.blood_type} on {self.donation_date}"

    class Meta:
        ordering = ['-donation_date']
