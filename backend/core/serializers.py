from rest_framework import serializers
from .models import Donor, BloodInventory, Donation
from datetime import date

class DonorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Donor
        fields = ['id', 'full_name', 'email', 'phone', 'age', 'blood_type', 'last_donation_date', 'address', 'created_at']
        read_only_fields = ['id', 'created_at']


class BloodInventorySerializer(serializers.ModelSerializer):
    class Meta:
        model = BloodInventory
        fields = ['id', 'blood_type', 'total_units', 'available_units', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


class DonationSerializer(serializers.ModelSerializer):
    donor_name = serializers.CharField(source='donor.full_name', read_only=True)
    donation_date = serializers.DateField(required=False, default=date.today)

    class Meta:
        model = Donation
        fields = ['id', 'donor', 'donor_name', 'blood_type', 'amount_units', 'donation_date', 'status', 'notes', 'created_at']
        read_only_fields = ['id', 'created_at']
