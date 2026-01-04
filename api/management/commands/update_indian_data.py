from django.core.management.base import BaseCommand
from api.models import Dustbins, Readings
import random
from datetime import datetime

class Command(BaseCommand):
    help = 'Update garbage levels for Indian cities with current data'

    def handle(self, *args, **options):
        self.stdout.write("🇮🇳 Updating Indian cities garbage data...")
        
        # Get all dustbins
        dustbins = Dustbins.objects.all()
        
        if not dustbins.exists():
            self.stdout.write(self.style.ERROR("No dustbins found. Run setup first."))
            return
        
        # Update each dustbin with realistic current data
        for dustbin in dustbins:
            # Generate realistic level based on city and time
            current_hour = datetime.now().hour
            
            # City-specific patterns
            if 'Delhi' in dustbin.location_name:
                base_level = 75 + random.randint(-20, 20)
            elif 'Mumbai' in dustbin.location_name:
                base_level = 80 + random.randint(-15, 15)
            elif 'Bangalore' in dustbin.location_name:
                base_level = 65 + random.randint(-25, 25)
            elif 'Kolkata' in dustbin.location_name:
                base_level = 70 + random.randint(-20, 20)
            elif 'Chennai' in dustbin.location_name:
                base_level = 60 + random.randint(-25, 25)
            elif 'Pune' in dustbin.location_name:
                base_level = 55 + random.randint(-30, 30)
            elif 'Jaipur' in dustbin.location_name:
                base_level = 50 + random.randint(-25, 25)
            elif 'Srinagar' in dustbin.location_name:
                base_level = 40 + random.randint(-20, 20)
            else:
                base_level = 60 + random.randint(-30, 30)
            
            # Adjust for time of day
            if 8 <= current_hour <= 10 or 18 <= current_hour <= 20:
                base_level += 10  # Peak hours
            elif current_hour >= 22 or current_hour <= 6:
                base_level -= 15  # Night hours
            
            # Ensure level is between 5-95
            level = max(5, min(95, base_level))
            
            # Create new reading
            Readings.objects.create(
                dustbin_id=dustbin.id,
                level=level
            )
            
            self.stdout.write(f"✅ {dustbin.location_name}: {level}% full")
        
        self.stdout.write(
            self.style.SUCCESS(f"Successfully updated {dustbins.count()} dustbins with current data!")
        )