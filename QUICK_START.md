# JIT Blood Bank - Quick Reference

## Start Servers (2 terminals)

**Terminal 1 - Backend:**
```powershell
cd "c:\Users\nehad\OneDrive\Desktop\nanna\minor project\backend"
python manage.py runserver
```

**Terminal 2 - Frontend:**
```powershell
cd "c:\Users\nehad\OneDrive\Desktop\nanna\minor project\frontend"
python serve.py
```

## URLs

| Service | URL | Purpose |
|---------|-----|---------|
| Frontend | http://127.0.0.1:5500/index.html | Main website |
| Inventory | http://127.0.0.1:5500/inventory.html | Live blood inventory |
| Donate | http://127.0.0.1:5500/donate.html | Register & record donations |
| API | http://127.0.0.1:8000/api/ | REST endpoints |
| Admin | http://127.0.0.1:8000/admin/ | Database management |

## Admin Credentials

- **Username:** nehad
- **Password:** (password you set)

## API Quick Test

### Get Inventory
```bash
curl http://127.0.0.1:8000/api/inventory/
```

### Register Donor
```bash
curl -X POST http://127.0.0.1:8000/api/donors/ \
  -H "Content-Type: application/json" \
  -d '{"full_name":"Test","phone":"+919999999999","blood_type":"A+","email":"test@example.com"}'
```

### Record Donation (auto-updates inventory)
```bash
curl -X POST http://127.0.0.1:8000/api/donations/ \
  -H "Content-Type: application/json" \
  -d '{"blood_type":"A+","amount_units":1,"donation_date":"2025-12-04","status":"completed"}'
```

## Key Features

✅ Donor registration & management
✅ Real-time blood inventory tracking
✅ Donation recording with auto-inventory update
✅ Admin dashboard
✅ RESTful API
✅ Mobile responsive frontend
✅ CORS enabled

## Database Models

- **Donor** - Donor information
- **BloodInventory** - Blood units by type
- **Donation** - Donation records

## Important Files

- `backend/config/settings.py` - Django configuration
- `backend/core/models.py` - Database models
- `backend/core/views.py` - API endpoints
- `frontend/script.js` - API integration
- `frontend/serve.py` - Frontend server

---

**Everything is ready! Open http://127.0.0.1:5500/index.html in your browser.**
