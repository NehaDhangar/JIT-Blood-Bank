#!/usr/bin/env python
"""Initialize database with standard blood types"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from core.models import BloodInventory

BLOOD_TYPES = ['O+', 'O-', 'A+', 'A-', 'B+', 'B-', 'AB+', 'AB-']

for bt in BLOOD_TYPES:
    BloodInventory.objects.get_or_create(blood_type=bt, defaults={'total_units': 0, 'available_units': 0})

print(f'✓ Initialized {len(BLOOD_TYPES)} blood types')
