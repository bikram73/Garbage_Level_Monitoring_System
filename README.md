# Garbage Level Monitoring System (GLMS) 🇮🇳

## 🗂️ Project Overview

The **Garbage Level Monitoring System** is an IoT-based smart waste management solution built with Django, specifically designed for Indian cities. This system provides real-time monitoring of garbage bin levels across major Indian metropolitan areas, helping municipalities and waste management companies optimize their collection routes and schedules.

## 🎯 Purpose

This project addresses the growing need for efficient waste management in Indian smart cities by:
- **Real-time Monitoring**: Track garbage levels in bins across major Indian cities
- **Route Optimization**: Help waste collection teams prioritize full bins
- **Cost Reduction**: Reduce unnecessary trips to empty bins in traffic-heavy Indian cities
- **Environmental Impact**: Minimize fuel consumption and carbon footprint
- **Data Analytics**: Provide insights into waste generation patterns specific to Indian urban areas

## 🇮🇳 **Current Indian Cities Coverage**

The system currently monitors garbage levels in **8 major Indian cities**:

1. **🏛️ Connaught Place, New Delhi** - National Capital Region
2. **🌊 Marine Drive, Mumbai** - Financial Capital  
3. **💻 Brigade Road, Bangalore** - IT Capital
4. **🎭 Park Street, Kolkata** - Cultural Capital
5. **🏛️ Anna Salai, Chennai** - South Indian Metro
6. **🎓 MG Road, Pune** - Educational Hub
7. **🏰 City Palace, Jaipur** - Pink City Heritage
8. **🏔️ Dal Lake, Srinagar** - Kashmir Valley

### **Live Data Example (Current Status):**
- **New Delhi**: 78% full ⚠️ (High Priority)
- **Mumbai**: 84% full 🚨 (Urgent Collection Needed)
- **Bangalore**: 48% full ✅ (Normal)
- **Kolkata**: 52% full ✅ (Normal)
- **Chennai**: 68% full ⚠️ (Monitor)
- **Pune**: 63% full ✅ (Normal)
- **Jaipur**: 62% full ✅ (Normal)
- **Srinagar**: 57% full ✅ (Normal)

## 🛠️ Technology Stack

- **Backend**: Django 5.1.4 (Python Web Framework)
- **Database**: SQLite (Development) / MySQL (Production Ready)
- **Frontend**: Bootstrap 3, HTML5, CSS3, JavaScript
- **IoT Integration**: RESTful API endpoints for sensor data
- **Charts**: Chart.js for real-time data visualization
- **Forms**: Django Crispy Forms with Bootstrap styling
- **Real-time Updates**: Auto-refresh dashboard every 10 seconds

## 📊 Key Features

### 1. **Real-time Indian Cities Dashboard**
- Live monitoring of garbage bins across 8 major Indian cities
- Color-coded indicators based on Indian waste management standards:
  - 🟢 **Green (0-60%)**: Normal - No immediate action needed
  - 🟡 **Yellow (61-80%)**: Monitor - Plan collection soon
  - 🔴 **Red (81-100%)**: Urgent - Immediate collection required
- Interactive charts with city-specific data

### 2. **Smart Indian City Patterns**
- **Peak Hours Detection**: Higher waste during 8-10 AM and 6-8 PM (Indian office hours)
- **City-Specific Algorithms**: Different waste patterns for different Indian cities:
  - **Delhi/Mumbai**: High density, frequent collection needed
  - **Bangalore/Pune**: IT city patterns with office waste cycles
  - **Kolkata/Chennai**: Traditional city patterns
  - **Jaipur**: Tourist city with seasonal variations
  - **Srinagar**: Lower density, weather-dependent patterns

### 3. **Real-time IoT Simulation**
- **Sensor Simulation**: `simulate_sensors.py` mimics real IoT sensors
- **Live Updates**: Data updates every 30 seconds with realistic changes
- **Time-based Patterns**: Waste levels change based on Indian city rhythms

### 4. **Enhanced API Integration**
- **Improved Endpoint**: `/api/{bin_id}/{level}/` with JSON responses
- **Error Handling**: Proper validation and error messages
- **Real-time Processing**: Instant data ingestion and dashboard updates

### 5. **Indian Cities Management**
- **Easy Data Updates**: `python manage.py update_indian_data`
- **Realistic Data Generation**: Based on actual Indian city waste patterns
- **Current Timestamps**: Always shows current date/time (2026)

## 🏗️ System Architecture

```
IoT Sensors → API Endpoints → Django Backend → Database → Indian Cities Dashboard
     ↓              ↓              ↓            ↓              ↓
Ultrasonic    RESTful API    Smart Processing  SQLite/MySQL   Real-time UI
Sensors       (JSON)         Indian Patterns   Database       Indian Cities
```

## 📱 User Interface

### Indian Cities Dashboard
![Dashboard1](results/SGLM_Dashboard.png "Real-time monitoring of Indian cities garbage bins")

### Detailed City View
![Dashboard2](results/SGLM_Dashboard1.png "Detailed bin information for specific Indian city locations")

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd Garbage_Level_Monitoring_System_Django
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Setup Indian cities data**
   ```bash
   python manage.py migrate
   python manage.py update_indian_data
   ```

4. **Create a superuser (optional)**
   ```bash
   python manage.py createsuperuser
   ```

5. **Start the development server**
   ```bash
   python manage.py runserver
   ```

6. **Access the application**
   - Main Application: http://127.0.0.1:8000/
   - Indian Cities Dashboard: http://127.0.0.1:8000/dashboard/
   - Admin Panel: http://127.0.0.1:8000/admin/

## 🤖 **Real-time IoT Simulation**

### Start Live Sensor Simulation
```bash
# Keep Django server running in one terminal
python manage.py runserver

# In another terminal, start sensor simulation
python simulate_sensors.py
```

**What happens:**
- 🤖 Simulates IoT sensors sending data every 30 seconds
- 📊 Realistic changes based on Indian city patterns and time of day
- 🔄 Dashboard auto-refreshes to show live updates
- 📱 See real-time garbage level changes across Indian cities

## 📡 API Usage

### Add Sensor Reading (Enhanced)
Send garbage level data from IoT sensors with improved error handling:

**Endpoint**: `GET /api/{dustbin_id}/{level}/`

**Examples**:
- `GET /api/1/85/` - Update Delhi bin to 85% full
- `GET /api/2/92/` - Update Mumbai bin to 92% full (urgent!)

**Response** (JSON):
```json
{
    "message": "Data saved successfully for dustbin 1",
    "dustbin_id": 1,
    "level": 85,
    "timestamp": "2026-01-04T13:45:00",
    "status": "success"
}
```

### Manual Testing
```bash
# Test API with curl
curl http://127.0.0.1:8000/api/1/75/

# Or use browser
http://127.0.0.1:8000/api/3/60/
```

## 🗄️ Database Schema

### Models
- **Dustbins**: Store Indian city locations and metadata
  - `location_name`: Indian city locations (e.g., "Connaught Place, New Delhi")
  - `created_on`, `updated_on`: Timestamps
- **Readings**: Store sensor data with timestamps
  - `dustbin_id`: Reference to Indian city dustbin
  - `level`: Garbage level percentage (0-100)
  - `recorded_on`: Current timestamp

## 🇮🇳 **Indian Cities Specific Features**

### City-wise Waste Patterns
- **Delhi**: High waste generation, frequent monitoring needed
- **Mumbai**: Very high density, critical collection timing
- **Bangalore**: IT city patterns, office hour peaks
- **Kolkata**: Dense population, traditional patterns
- **Chennai**: Coastal city considerations
- **Pune**: Growing city, mixed patterns
- **Jaipur**: Tourist influx variations
- **Srinagar**: Weather-dependent, lower baseline

### Peak Hours (Indian Context)
- **Morning Rush**: 8-10 AM (office commute)
- **Evening Rush**: 6-8 PM (return commute)
- **Night Hours**: 10 PM - 6 AM (reduced activity)

## 🔧 Management Commands

### Update Indian Cities Data
```bash
# Generate fresh realistic data for all Indian cities
python manage.py update_indian_data
```

### Generate Realistic Data
```bash
# Run the data generation script
python generate_realistic_data.py
```

## 📈 **Current Capabilities**

✅ **8 Major Indian Cities** monitored in real-time  
✅ **Current Timestamps** (January 2026)  
✅ **Realistic Data Patterns** based on Indian city behaviors  
✅ **Live IoT Simulation** with 30-second updates  
✅ **Enhanced API** with JSON responses and error handling  
✅ **Smart Color Coding** for Indian waste management standards  
✅ **City-specific Algorithms** for different Indian metropolitan areas  
✅ **Peak Hours Detection** based on Indian urban patterns  

## 🌍 Use Cases (Indian Context)

1. **Municipal Corporations**: Delhi, Mumbai, Bangalore city waste management
2. **Smart City Initiatives**: Government of India Smart Cities Mission
3. **IT Parks**: Bangalore, Pune, Hyderabad tech campuses
4. **Tourist Areas**: Jaipur heritage sites, Kashmir valley
5. **Metro Stations**: Delhi Metro, Mumbai Local train stations
6. **Commercial Areas**: Connaught Place, Brigade Road shopping districts

## 🔐 Security Features

- CSRF protection on all forms
- User authentication and session management
- SQL injection prevention through Django ORM
- XSS protection with template escaping
- API input validation and error handling

## 🔧 Configuration

### Database Configuration
- Development: SQLite (default)
- Production: MySQL (uncomment in settings.py)

### Environment Settings
- Debug mode: Enabled for development
- Static files: Configured for Bootstrap and custom CSS/JS
- Time zone: Asia/Calcutta (Indian Standard Time)

## 🔮 Future Enhancements (India-Specific)

- [ ] **More Indian Cities**: Hyderabad, Ahmedabad, Lucknow, Bhopal
- [ ] **Regional Languages**: Hindi, Tamil, Bengali interface support
- [ ] **Indian Festivals Impact**: Diwali, Holi waste pattern analysis
- [ ] **Monsoon Considerations**: Weather-based collection adjustments
- [ ] **Traffic Integration**: Indian traffic patterns for route optimization
- [ ] **Mobile App**: Hindi/English bilingual field worker app
- [ ] **WhatsApp Integration**: Alerts via WhatsApp (popular in India)

## 🤝 Contributing

This project demonstrates IoT integration with web technologies for Indian smart city solutions, specifically addressing waste management challenges in Indian metropolitan areas.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

**Built with ❤️ for Smart Indian Cities** 🇮🇳