#!/usr/bin/env python
import os
import sys
import django
import random
from datetime import datetime, timedelta

# Setup Django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "sglm.settings")
django.setup()

from api.models import Dustbins, Readings

def generate_realistic_data():
    """Generate realistic garbage levels for Indian cities"""
    
    # Clear existing readings
    Readings.objects.all().delete()
    
    # Get all dustbins
    dustbins = Dustbins.objects.all()
    
    # Generate realistic data for each bin
    for dustbin in dustbins:
        # Different cities have different waste patterns
        city_patterns = {
            'Delhi': {'base': 70, 'variance': 20},      # High waste generation
            'Mumbai': {'base': 75, 'variance': 15},     # Very high density
            'Bangalore': {'base': 60, 'variance': 25},  # IT city, moderate
            'Kolkata': {'base': 65, 'variance': 20},    # Dense population
            'Chennai': {'base': 55, 'variance': 25},    # Coastal city
            'Pune': {'base': 50, 'variance': 30},       # Growing city
            'Jaipur': {'base': 45, 'variance': 25},     # Tourist city
            'Srinagar': {'base': 35, 'variance': 20}    # Lower density
        }
        
        # Determine city from location name
        city = 'Delhi'  # default
        for city_name in city_patterns.keys():
            if city_name in dustbin.location_name:
                city = city_name
                break
        
        pattern = city_patterns[city]
        
        # Generate level based on time of day and city pattern
        current_hour = datetime.now().hour
        
        # Peak hours: 8-10 AM, 6-8 PM (higher waste)
        if 8 <= current_hour <= 10 or 18 <= current_hour <= 20:
            base_level = pattern['base'] + 10
        # Night hours: 10 PM - 6 AM (lower waste)
        elif current_hour >= 22 or current_hour <= 6:
            base_level = pattern['base'] - 15
        else:
            base_level = pattern['base']
        
        # Add random variance
        level = base_level + random.randint(-pattern['variance'], pattern['variance'])
        
        # Ensure level is between 0-100
        level = max(0, min(100, level))
        
        # Create reading with current timestamp
        reading = Readings.objects.create(
            dustbin_id=dustbin.id,
            level=level
        )
        
        print(f"✅ {dustbin.location_name}: {level}% full")

if __name__ == "__main__":
    print("🇮🇳 Generating realistic data for Indian cities...")
    generate_realistic_data()
    print("✅ Data generation complete!")