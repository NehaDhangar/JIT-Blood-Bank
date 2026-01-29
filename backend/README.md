# JIT Blood Bank Django Backend

A simple Django REST Framework backend for blood bank management.

## Quick Start

### Windows
```powershell
cd backend
setup.bat
```

### macOS/Linux
```bash
cd backend
chmod +x setup.sh
./setup.sh
```

The setup script will:
1. Create a virtual environment
2. Install dependencies
3. Run migrations
4. Initialize blood types
5. Create a superuser
6. Start the development server

## API Endpoints

- `GET /api/donors/` - List all donors
- `POST /api/donors/` - Create a donor
- `GET /api/inventory/` - List blood inventory
- `GET /api/donations/` - List donations
- `POST /api/donations/` - Record a donation (auto-updates inventory)

## Admin Dashboard

After starting the server, go to `http://127.0.0.1:8000/admin/` to manage data.

## Features

- ✓ Donor management with blood type
- ✓ Blood inventory tracking
- ✓ Donation recording with auto-inventory update
- ✓ RESTful API with DRF
- ✓ Admin interface
- ✓ CORS enabled for development
