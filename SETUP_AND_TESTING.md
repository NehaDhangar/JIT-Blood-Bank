# Setup & Testing Guide - New Donation Features

## Quick Setup

### 1. Apply Database Migrations
```bash
cd backend
python manage.py migrate
```

This adds three new fields to the Donor table:
- `gender` (M/F/O)
- `weight` (decimal, in kg)
- `next_eligible_date` (auto-calculated)

### 2. Start Backend Server
```bash
python manage.py runserver
```

The server should run at `http://127.0.0.1:8000/`

### 3. Access Frontend
Open your browser and navigate to:
```
http://localhost:8000/frontend/index.html
```

Or serve the frontend with:
```bash
cd frontend
python serve.py
```

---

## Testing the Features

### Test 1: Register a Donor with Weight Validation

1. Go to **Donate** page
2. Fill in the form:
   - Full Name: `John Smith`
   - Age: `30`
   - Gender: `Male`
   - Weight: `75` (kg)
   - Blood Type: `O+`
   - Phone: `9876543210`
   - Email: `john@example.com`
3. Click **Register**
4. You should see: "Registration successful. Your ID is: 1. Thank you!"

**Test invalid weight:**
- Try weight: `45` kg → Should show error: "Minimum weight requirement is 50 kg."

### Test 2: Check Donor Eligibility

1. Go to **Donation History** page
2. Enter Donor ID: `1`
3. Click **Check Status**
4. You should see:
   - ✓ ELIGIBLE (green box)
   - Gender: Male
   - Weight: 75 kg
   - Next Eligible Date: - (never donated yet)
   - Donation Gap: 120 days

### Test 3: Record a Donation

1. On **Donation History** page, scroll to **Record New Donation**
2. Fill in:
   - Donor ID: `1`
   - Blood Type: `O+`
   - Units: `1`
   - Donation Date: (today)
3. Click **Record Donation**
4. You should see: "✓ Donation recorded successfully! Next eligible date has been automatically updated."

### Test 4: Check Updated Eligibility (Gender-Based Gap)

1. Go back and check Donor ID `1` again
2. Now you should see:
   - ✗ NOT ELIGIBLE (red box)
   - Last Donation: (today's date)
   - Next Eligible Date: (today + 120 days for male)
   - Message: "Not eligible. Next donation eligible on [date] (120 days remaining)"

### Test 5: Test Female Donor (90-Day Gap)

1. Go to **Donate** page
2. Register a female donor:
   - Full Name: `Jane Doe`
   - Age: `28`
   - Gender: `Female`
   - Weight: `60` kg
   - Blood Type: `A+`
   - Phone: `9123456789`
   - Email: `jane@example.com`
3. ID should be: `2`

4. Record a donation for Jane (ID 2)
5. Check eligibility again
6. Next Eligible Date should be: today + 90 days (not 120)

### Test 6: View Donation History

1. On **Donation History** page, enter any Donor ID who has donations
2. Should see:
   - Total Donations: count
   - Total Units: sum
   - Table with columns: Date, Blood Type, Units, Status, Notes

### Test 7: View Donation Statistics

1. Go to **Donation History** page
2. Statistics by gender should show at bottom:
   - Total Male Donations
   - Total Female Donations

---

## API Testing (Using curl or Postman)

### Create a Donor
```bash
curl -X POST http://127.0.0.1:8000/api/donors/ \
  -H "Content-Type: application/json" \
  -d '{
    "full_name": "Test Donor",
    "age": 30,
    "gender": "M",
    "weight": 75,
    "blood_type": "O+",
    "phone": "9876543210",
    "email": "test@example.com"
  }'
```

### Check Eligibility
```bash
curl http://127.0.0.1:8000/api/donors/1/eligibility_check/
```

Expected response:
```json
{
  "donor_id": 1,
  "donor_name": "Test Donor",
  "is_eligible": true,
  "message": "Eligible to donate",
  "gender": "Male",
  "weight": 75.0,
  "last_donation_date": null,
  "next_eligible_date": null,
  "donation_gap_days": 120
}
```

### Record a Donation
```bash
curl -X POST http://127.0.0.1:8000/api/donations/ \
  -H "Content-Type: application/json" \
  -d '{
    "donor": 1,
    "blood_type": "O+",
    "amount_units": 1,
    "donation_date": "2025-02-22",
    "status": "completed"
  }'
```

### Check Updated Eligibility (Should be ineligible)
```bash
curl http://127.0.0.1:8000/api/donors/1/eligibility_check/
```

Expected response will show `is_eligible: false` and `next_eligible_date` will be 120 days in future.

### Get Donation History
```bash
curl http://127.0.0.1:8000/api/donors/1/donation_history/
```

Expected response:
```json
{
  "donor": { /* donor details */ },
  "total_donations": 1,
  "total_units": 1,
  "donation_history": [
    {
      "id": 1,
      "donation_date": "2025-02-22",
      "blood_type": "O+",
      "amount_units": 1,
      "status": "completed"
    }
  ]
}
```

### Get Statistics by Gender
```bash
curl http://127.0.0.1:8000/api/donations/statistics/
```

Expected response:
```json
{
  "total_donations": 2,
  "total_units_collected": 2,
  "by_gender": {
    "Male": {"count": 1, "units": 1},
    "Female": {"count": 1, "units": 1}
  }
}
```

---

## Validation Error Testing

### Try donating when ineligible
```bash
curl -X POST http://127.0.0.1:8000/api/donations/ \
  -H "Content-Type: application/json" \
  -d '{
    "donor": 1,
    "blood_type": "O+",
    "amount_units": 1,
    "donation_date": "2025-02-23",
    "status": "completed"
  }'
```

Expected 400 error:
```json
{
  "error": "Donor is not eligible to donate",
  "message": "Not eligible. Next donation eligible on 2025-06-23 (119 days remaining)",
  "donor": "Test Donor"
}
```

### Try donating with insufficient weight
```bash
curl -X POST http://127.0.0.1:8000/api/donors/ \
  -H "Content-Type: application/json" \
  -d '{
    "full_name": "Underweight Donor",
    "age": 25,
    "gender": "F",
    "weight": 45,
    "blood_type": "A+",
    "phone": "9123456789",
    "email": "light@example.com"
  }'

# Then try to donate
curl -X POST http://127.0.0.1:8000/api/donations/ \
  -H "Content-Type: application/json" \
  -d '{
    "donor": 3,
    "blood_type": "A+",
    "amount_units": 1,
    "donation_date": "2025-02-22",
    "status": "completed"
  }'
```

Expected 400 error:
```json
{
  "error": "Donor is not eligible to donate",
  "message": "Minimum weight requirement is 50 kg",
  "donor": "Underweight Donor"
}
```

---

## Admin Interface Testing

1. Go to Django Admin: `http://127.0.0.1:8000/admin/`
2. Login with superuser credentials
3. Click on "Donors"
4. You should see:
   - Gender column
   - Weight column
   - Next Eligible Date column
   - Can filter by Gender
   - Can filter by Blood Type
5. Click on any donor to edit
6. Verify new fields are displayed
7. Click on "Donations"
8. Can filter by Gender (of donor)

---

## Files Changed/Created

### Backend
- `backend/core/models.py` - Added fields to Donor, updated Donation.save()
- `backend/core/serializers.py` - Added new fields and methods
- `backend/core/views.py` - Added eligibility_check and donation_history endpoints
- `backend/core/admin.py` - Enhanced admin interface
- `backend/core/migrations/0002_donor_gender_weight_and_eligibility.py` - Migration file

### Frontend
- `frontend/donations.html` - **NEW** - Complete donation dashboard
- `frontend/donate.html` - Updated with gender and weight fields
- `frontend/script.js` - Updated donor registration form handling
- `frontend/index.html` - Added "Donation History" nav link
- `frontend/about.html` - Added "Donation History" nav link
- `frontend/services.html` - Added "Donation History" nav link
- `frontend/inventory.html` - Added "Donation History" nav link
- `frontend/contact.html` - Added "Donation History" nav link

### Documentation
- `FEATURES_UPDATE.md` - Comprehensive feature documentation
- `SETUP_AND_TESTING.md` - This file

---

## Troubleshooting

### 1. Migration Error: "No migrations to apply"
- The migration file should exist at `backend/core/migrations/0002_donor_gender_weight_and_eligibility.py`
- If not, create it manually

### 2. API Returns 404
- Ensure Django backend is running on `http://127.0.0.1:8000/`
- Check that you're not behind a proxy

### 3. Frontend shows "Cannot fetch donor information"
- Check browser console (F12) for errors
- Verify backend API URL in donations.html: `const API_BASE_URL = 'http://localhost:8000/api';`
- Make sure backend server is running

### 4. Donation not recorded despite eligible donor
- Check HTTP status code in network tab (F12)
- Verify donation_date is not in the future
- Ensure status is "completed"

### 5. next_eligible_date not updating
- Check that donation status = "completed" (not "scheduled")
- Verify migration has been applied: `python manage.py showmigrations core`

---

## Next Steps

1. ✅ Apply migrations
2. ✅ Start backend
3. ✅ Test registration with weight validation
4. ✅ Test donation recording
5. ✅ Check eligibility endpoints
6. ✅ View donation history
7. ✅ Check stats by gender

All features should be working! You can now:
- Register donors with gender and weight
- Enforce 50kg minimum weight
- Automatically calculate next eligible dates (90 days for females, 120 for males)
- View complete donation history per donor
- Track donations by gender
- Prevent ineligible donors from donating
