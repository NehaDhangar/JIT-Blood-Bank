from django.contrib import admin
from .models import Donor, BloodInventory, Donation

@admin.register(Donor)
class DonorAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'phone', 'blood_type', 'created_at')
    search_fields = ('full_name', 'email', 'phone')
    list_filter = ('blood_type', 'created_at')

@admin.register(BloodInventory)
class BloodInventoryAdmin(admin.ModelAdmin):
    list_display = ('blood_type', 'available_units', 'total_units', 'updated_at')
    readonly_fields = ('created_at', 'updated_at')

@admin.register(Donation)
class DonationAdmin(admin.ModelAdmin):
    list_display = ('blood_type', 'amount_units', 'donation_date', 'donor', 'status')
    list_filter = ('blood_type', 'status', 'donation_date')
    search_fields = ('donor__full_name', 'blood_type')
