# JIT Blood Bank Project - Complete Setup Guide

## 📋 Project Overview

A full-stack blood bank management system with:
- **Frontend:** HTML/CSS/JavaScript with responsive UI
- **Backend:** Django REST Framework API
- **Database:** SQLite (development)
- **Features:** Donor management, blood inventory tracking, donation recording

---

## 🚀 Quick Start (5 minutes)

### Prerequisites
- Python 3.8+ installed
- Git (optional)

### Step 1: Start the Backend (Django)

```powershell
cd "c:\Users\nehad\OneDrive\Desktop\nanna\minor project\backend"
python manage.py runserver
```

**Expected output:**
```
Starting development server at http://127.0.0.1:8000/
```

### Step 2: Start the Frontend (in another terminal)

```powershell
cd "c:\Users\nehad\OneDrive\Desktop\nanna\minor project\frontend"
python serve.py
```

**Expected output:**
```
Frontend server running at http://127.0.0.1:5500/
```

### Step 3: Open in Browser

- **Frontend:** http://127.0.0.1:5500/index.html
- **Admin Panel:** http://127.0.0.1:8000/admin/ (username: `nehad`)

---

## 📁 Project Structure

```
minor project/
├── backend/                    # Django REST API
│   ├── manage.py              # Django management script
│   ├── requirements.txt        # Python dependencies
│   ├── init_db.py             # Initialize blood types
│   ├── setup.bat              # Windows setup script
│   ├── setup.sh               # Unix setup script
│   ├── config/                # Django project settings
│   │   ├── settings.py        # Configuration
│   │   ├── urls.py            # URL routing
│   │   ├── wsgi.py
│   │   └── asgi.py
│   ├── core/                  # Main app
│   │   ├── models.py          # Donor, BloodInventory, Donation models
│   │   ├── views.py           # API viewsets
│   │   ├── serializers.py     # DRF serializers
│   │   ├── admin.py           # Admin interface
│   │   └── migrations/        # Database migrations
│   └── db.sqlite3             # Database
│
└── frontend/                  # HTML/CSS/JavaScript frontend
    ├── index.html             # Home page
    ├── about.html             # About page
    ├── services.html          # Services page
    ├── inventory.html         # Blood inventory (dynamic)
    ├── donate.html            # Donor registration & donation form
    ├── contact.html           # Contact page
    ├── style.css              # Styling
    ├── script.js              # API integration
    ├── serve.py               # Frontend server
    ├── logoo.png              # Logo
    └── logo-placeholder.png   # Placeholder
```

---

## 🔌 API Endpoints

### Base URL: `http://127.0.0.1:8000/api/`

#### Donors
- `GET /donors/` - List all donors
- `POST /donors/` - Register a new donor
- `GET /donors/{id}/` - Get donor details
- `PUT /donors/{id}/` - Update donor
- `DELETE /donors/{id}/` - Delete donor

**Example POST payload:**
```json
{
  "full_name": "John Doe",
  "email": "john@example.com",
  "phone": "+911234567890",
  "age": 25,
  "blood_type": "A+",
  "address": "123 Street, City"
}
```

#### Blood Inventory
- `GET /inventory/` - List all blood types
- `GET /inventory/{blood_type}/` - Get specific blood type
- `POST /inventory/add_units/` - Add units
- `POST /inventory/use_units/` - Use units
- `GET /inventory/summary/` - Get inventory summary

**Example response:**
```json
{
  "id": 1,
  "blood_type": "A+",
  "total_units": 50,
  "available_units": 45
}
```

#### Donations
- `GET /donations/` - List all donations
- `POST /donations/` - Record a donation
- `GET /donations/by_blood_type/?blood_type=A+` - Filter by blood type
- `GET /donations/statistics/` - Donation statistics

**Example POST payload:**
```json
{
  "blood_type": "A+",
  "amount_units": 1,
  "donation_date": "2025-12-04",
  "status": "completed"
}
```

---

## 🛠️ Manual Setup (if not using setup scripts)

### Windows PowerShell

```powershell
# Navigate to backend
cd "c:\Users\nehad\OneDrive\Desktop\nanna\minor project\backend"

# Create virtual environment
python -m venv venv
.\venv\Scripts\activate.bat

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate
python manage.py makemigrations core

# Initialize database
python init_db.py

# Create admin user (skip if already exists)
python manage.py createsuperuser

# Start server
python manage.py runserver
```

### macOS/Linux

```bash
cd "c:/Users/nehad/OneDrive/Desktop/nanna/minor project/backend"
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py makemigrations core
python init_db.py
python manage.py createsuperuser
python manage.py runserver
```

---

## 📱 Frontend Features

### Pages
1. **Home** (`index.html`) - Welcome & overview
2. **About** (`about.html`) - Blood bank information
3. **Services** (`services.html`) - Services offered
4. **Inventory** (`inventory.html`) - Live blood inventory from backend
5. **Donate** (`donate.html`) - Donor registration & donation forms
6. **Contact** (`contact.html`) - Contact information

### Dynamic Features
- **Inventory Page:** Fetches live blood type data from backend
- **Donor Registration:** Saves to backend database
- **Donation Recording:** Auto-updates inventory when donation is recorded
- **Mobile Responsive:** Works on all devices

---

## 🔐 Admin Panel

Access at: `http://127.0.0.1:8000/admin/`

**Login Credentials:**
- Username: `nehad`
- Password: (use the one you set during setup)

**Manage:**
- Donors - Add, edit, delete donors
- Blood Inventory - Track units by blood type
- Donations - View and manage donation records

---

## ✅ Testing Checklist

- [ ] Backend running at `http://127.0.0.1:8000/`
- [ ] Frontend running at `http://127.0.0.1:5500/`
- [ ] Inventory page loads blood types from backend
- [ ] Can register a donor from donate page
- [ ] Can record a donation (inventory updates)
- [ ] Admin panel accessible and shows data
- [ ] CORS working (no errors in browser console)

---

## 🐛 Troubleshooting

### Backend won't start
```powershell
# Check Python installation
python --version

# Reinstall packages
pip install -r requirements.txt

# Reset database if corrupted
del db.sqlite3
python manage.py migrate
python init_db.py
```

### Frontend can't connect to backend
- Ensure backend is running: `http://127.0.0.1:8000/`
- Check browser console for CORS errors
- Verify `baseApiUrl` in `script.js` is correct

### Port already in use
```powershell
# Change backend port
python manage.py runserver 8001

# Change frontend port (edit serve.py)
# Change PORT = 5500 to PORT = 5501
```

---

## 📊 Database Models

### Donor
- full_name (string)
- email (email)
- phone (string)
- age (integer)
- blood_type (choice: O+, O-, A+, A-, B+, B-, AB+, AB-)
- last_donation_date (date)
- address (text)
- created_at (datetime)

### BloodInventory
- blood_type (unique choice)
- total_units (integer)
- available_units (integer)
- created_at, updated_at (datetime)

### Donation
- donor (FK to Donor)
- blood_type (choice)
- amount_units (integer)
- donation_date (date)
- status (choice: scheduled, completed, cancelled)
- notes (text)
- created_at (datetime)

---

## 🚢 Deployment Notes

For production:
1. Change `DEBUG = False` in `config/settings.py`
2. Use environment variables for sensitive data
3. Set `ALLOWED_HOSTS` properly
4. Use PostgreSQL instead of SQLite
5. Serve frontend from CDN or web server
6. Use HTTPS everywhere
7. Restrict CORS origins

---

## 📞 Support

For issues or questions:
1. Check browser console for errors (F12)
2. Check terminal output for Django errors
3. Review API responses in Network tab
4. Check database in admin panel

---

**Status:** ✅ Ready for development and testing
**Last Updated:** December 4, 2025
