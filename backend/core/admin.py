from django.contrib import admin
from .models import Donor, BloodInventory, Donation

@admin.register(Donor)
class DonorAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'phone', 'gender', 'weight', 'blood_type', 'next_eligible_date', 'created_at')
    search_fields = ('full_name', 'email', 'phone')
    list_filter = ('blood_type', 'gender', 'created_at')
    readonly_fields = ('next_eligible_date', 'created_at')
    fieldsets = (
        ('Personal Information', {
            'fields': ('full_name', 'email', 'phone', 'age', 'gender', 'weight')
        }),
        ('Medical Information', {
            'fields': ('blood_type', 'last_donation_date', 'next_eligible_date')
        }),
        ('Address', {
            'fields': ('address',)
        }),
        ('Metadata', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )

@admin.register(BloodInventory)
class BloodInventoryAdmin(admin.ModelAdmin):
    list_display = ('blood_type', 'available_units', 'total_units', 'updated_at')
    readonly_fields = ('created_at', 'updated_at')

@admin.register(Donation)
class DonationAdmin(admin.ModelAdmin):
    list_display = ('blood_type', 'amount_units', 'donation_date', 'donor', 'status', 'created_at')
    list_filter = ('blood_type', 'status', 'donation_date', 'donor__gender')
    search_fields = ('donor__full_name', 'blood_type')
    readonly_fields = ('created_at',)
    fieldsets = (
        ('Donation Details', {
            'fields': ('donor', 'blood_type', 'amount_units', 'donation_date', 'status')
        }),
        ('Notes', {
            'fields': ('notes',)
        }),
        ('Metadata', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )

