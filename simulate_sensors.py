#!/usr/bin/env python
import requests
import random
import time
from datetime import datetime

# Your Django server URL
BASE_URL = "http://127.0.0.1:8000"

def simulate_sensor_updates():
    """Simulate IoT sensors sending data to the API"""
    
    # Indian cities with their dustbin IDs
    cities = {
        1: "Connaught Place, New Delhi",
        2: "Marine Drive, Mumbai", 
        3: "Brigade Road, Bangalore",
        4: "Park Street, Kolkata",
        5: "Anna Salai, Chennai",
        6: "MG Road, Pune",
        7: "City Palace, Jaipur",
        8: "Dal Lake, Srinagar"
    }
    
    print("🤖 Starting IoT sensor simulation...")
    print("📡 Sensors will send data every 30 seconds")
    print("🔄 Press Ctrl+C to stop\n")
    
    try:
        while True:
            # Randomly select a dustbin to update
            dustbin_id = random.choice(list(cities.keys()))
            city_name = cities[dustbin_id]
            
            # Get current level and simulate realistic change
            # In real IoT, sensors would measure actual garbage level
            current_time = datetime.now()
            
            # Simulate realistic level changes based on time
            if 7 <= current_time.hour <= 9:  # Morning rush
                level_change = random.randint(2, 8)
            elif 17 <= current_time.hour <= 19:  # Evening rush  
                level_change = random.randint(3, 10)
            elif 22 <= current_time.hour or current_time.hour <= 5:  # Night
                level_change = random.randint(-2, 1)
            else:  # Normal hours
                level_change = random.randint(-1, 5)
            
            # Generate new level (simulate sensor reading)
            base_levels = {1: 85, 2: 80, 3: 70, 4: 60, 5: 65, 6: 45, 7: 40, 8: 35}
            new_level = base_levels[dustbin_id] + random.randint(-15, 15)
            new_level = max(5, min(95, new_level))  # Keep between 5-95%
            
            # Send data to API (simulate IoT sensor)
            api_url = f"{BASE_URL}/api/{dustbin_id}/{new_level}/"
            
            try:
                response = requests.get(api_url, timeout=5)
                if response.status_code == 302:  # Redirect means success
                    timestamp = current_time.strftime("%Y-%m-%d %H:%M:%S")
                    print(f"📊 {timestamp} | Bin {dustbin_id} ({city_name}): {new_level}% full")
                else:
                    print(f"❌ Error updating Bin {dustbin_id}: HTTP {response.status_code}")
            except requests.exceptions.RequestException as e:
                print(f"🔌 Connection error: {e}")
                print("   Make sure Django server is running on http://127.0.0.1:8000")
            
            # Wait 30 seconds before next update
            time.sleep(30)
            
    except KeyboardInterrupt:
        print("\n🛑 Sensor simulation stopped")
        print("📈 Check your dashboard for updated data!")

if __name__ == "__main__":
    simulate_sensor_updates()