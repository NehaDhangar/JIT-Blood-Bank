from rest_framework import serializers
from .models import Donor, BloodInventory, Donation
from datetime import date

class DonorSerializer(serializers.ModelSerializer):
    donation_gap_days = serializers.SerializerMethodField()
    is_eligible = serializers.SerializerMethodField()
    eligibility_message = serializers.SerializerMethodField()

    class Meta:
        model = Donor
        fields = ['id', 'full_name', 'email', 'phone', 'age', 'gender', 'weight', 'blood_type', 
                  'last_donation_date', 'next_eligible_date', 'address', 'donation_gap_days', 
                  'is_eligible', 'eligibility_message', 'created_at']
        read_only_fields = ['id', 'created_at', 'next_eligible_date']

    def get_donation_gap_days(self, obj):
        return obj.get_donation_gap_days()

    def get_is_eligible(self, obj):
        is_eligible, _ = obj.is_eligible_to_donate()
        return is_eligible

    def get_eligibility_message(self, obj):
        _, message = obj.is_eligible_to_donate()
        return message


class BloodInventorySerializer(serializers.ModelSerializer):
    class Meta:
        model = BloodInventory
        fields = ['id', 'blood_type', 'total_units', 'available_units', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


class DonationSerializer(serializers.ModelSerializer):
    donor_name = serializers.CharField(source='donor.full_name', read_only=True)
    donor_gender = serializers.CharField(source='donor.get_gender_display', read_only=True)
    donation_date = serializers.DateField(required=False, default=date.today)

    class Meta:
        model = Donation
        fields = ['id', 'donor', 'donor_name', 'donor_gender', 'blood_type', 'amount_units', 
                  'donation_date', 'status', 'notes', 'created_at']
        read_only_fields = ['id', 'created_at']
