from django.db import models
from datetime import timedelta
from django.core.exceptions import ValidationError

BLOOD_TYPE_CHOICES = [
    ('O+', 'O+'), ('O-', 'O-'), ('A+', 'A+'), ('A-', 'A-'),
    ('B+', 'B+'), ('B-', 'B-'), ('AB+', 'AB+'), ('AB-', 'AB-'),
]

GENDER_CHOICES = [
    ('M', 'Male'),
    ('F', 'Female'),
    ('O', 'Other'),
]

class Donor(models.Model):
    full_name = models.CharField(max_length=200)
    email = models.EmailField(blank=True, null=True)
    phone = models.CharField(max_length=30)
    age = models.PositiveSmallIntegerField(blank=True, null=True)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, blank=True, null=True)
    weight = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True, help_text="Weight in kg")
    blood_type = models.CharField(max_length=3, choices=BLOOD_TYPE_CHOICES, blank=True, null=True)
    last_donation_date = models.DateField(blank=True, null=True)
    next_eligible_date = models.DateField(blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name} ({self.blood_type or 'N/A'})"

    def get_donation_gap_days(self):
        """Returns donation gap in days based on gender (90 for female, 120 for male)"""
        if self.gender == 'F':
            return 90
        else:  # M or O default to 120
            return 120

    def is_eligible_to_donate(self):
        """Check if donor is eligible to donate based on age, weight, and next eligible date"""
        from django.utils import timezone
        
        # Check age
        if self.age is None or self.age < 18:
            return False, f"Minimum age requirement is 18 years (Current age: {self.age})"
        
        # Check weight
        if self.weight is None or self.weight < 50:
            return False, f"Minimum weight requirement is 50 kg (Current weight: {self.weight})"
        
        # Check next eligible date
        if self.next_eligible_date and self.next_eligible_date > timezone.now().date():
            days_left = (self.next_eligible_date - timezone.now().date()).days
            return False, f"Not eligible. Next donation eligible on {self.next_eligible_date} ({days_left} days remaining)"
        
        return True, "Eligible to donate"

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

    def save(self, *args, **kwargs):
        """Auto-update donor's next_eligible_date when donation is completed"""
        super().save(*args, **kwargs)
        
        if self.donor and self.status == 'completed':
            # Update donor's last_donation_date
            self.donor.last_donation_date = self.donation_date
            
            # Calculate next_eligible_date based on gender
            gap_days = self.donor.get_donation_gap_days()
            self.donor.next_eligible_date = self.donation_date + timedelta(days=gap_days)
            
            self.donor.save()

    class Meta:
        ordering = ['-donation_date']

