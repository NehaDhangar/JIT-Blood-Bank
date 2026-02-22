# Quick Reference - Blood Bank Donation Features

## What Was Added

### New Database Fields (Donor Table)
```
gender          → Choices: M (Male), F (Female), O (Other)
weight          → Decimal number in kg (minimum 50 kg required)
next_eligible_date → Date when donor can donate again (auto-calculated)
```

### New API Endpoints
```
GET  /api/donors/{id}/eligibility_check/
     → Returns: is_eligible, message, next_eligible_date, donation_gap_days

GET  /api/donors/{id}/donation_history/
     → Returns: donor info, total donations, complete history table
```

### Enhanced Endpoints
```
POST /api/donations/
     → Now validates donor eligibility before recording
     → Auto-updates next_eligible_date on successful donation

GET  /api/donations/statistics/
     → Now includes breakdown by gender
```

### New Frontend Page
```
donations.html
  → Look up donor by ID
  → View eligibility status (green if eligible, red if not)
  → See complete donation history
  → Record new donations
  → View statistics by gender
```

---

## How to Use

### Step 1: Register a Donor
- Go to "Donate" page
- Fill form: Name, Age, **Gender**, **Weight**, Blood Type, Phone, Email
- Click Register
- Note the Donor ID (e.g., "1")

### Step 2: Check Eligibility
- Go to "Donation History" page
- Enter Donor ID
- Click "Check Status"
- See: ✓ ELIGIBLE or ✗ NOT ELIGIBLE
- See: Weight, Gender, Next Eligible Date

### Step 3: Record a Donation
- On Donation History page, scroll to "Record New Donation"
- Enter: Donor ID, Blood Type, Units, Donation Date
- Click "Record Donation"
- System auto-calculates next eligible date:
  - **Female: 90 days** from donation date
  - **Male/Other: 120 days** from donation date

### Step 4: View History
- Enter Donor ID again
- See complete table of all donations
- See statistics: Total Donations, Total Units

---

## Key Features Explained

### Feature 1: Gender-Based Donation Gap
- **What:** Different wait times between donations based on gender
- **Female:** 90 days between donations
- **Male:** 120 days between donations
- **Auto:** System calculates automatically, no manual entry needed

### Feature 2: Weight Validation
- **What:** Minimum weight requirement for donors
- **Minimum:** 50 kg
- **Enforced:** During registration and donation recording
- **Error:** "Minimum weight requirement is 50 kg" if too light

### Feature 3: Donation History
- **What:** Complete record of all donations per donor
- **Shows:** Date, Blood Type, Units, Status, Notes
- **Access:** Click donor ID on Donation History page
- **Stats:** Total donations and total units donated

### Feature 4: Auto Next Eligible Date
- **What:** System automatically calculates when donor can donate again
- **When:** After each completed donation
- **How:** Based on gender (90 or 120 days)
- **View:** See in "Next Eligible Date" field

---

## Validation Rules

### Weight Check
```
Weight >= 50 kg   → ✓ OK
Weight < 50 kg    → ✗ FAIL
  Error: "Minimum weight requirement is 50 kg"
```

### Donation Eligibility Check
```
If any of these are true:
  - Weight < 50 kg
  - Today < next_eligible_date
  
Then: Donation REJECTED
      Error message explains why
```

### Donation Gap Calculation
```
Female:
  next_eligible_date = donation_date + 90 days

Male/Other:
  next_eligible_date = donation_date + 120 days
```

---

## API Examples

### Register Donor with Gender & Weight
```bash
curl -X POST http://127.0.0.1:8000/api/donors/ \
  -H "Content-Type: application/json" \
  -d '{
    "full_name": "John Doe",
    "age": 30,
    "gender": "M",
    "weight": 75,
    "blood_type": "O+",
    "phone": "9876543210",
    "email": "john@example.com"
  }'
```

### Check Eligibility
```bash
curl http://127.0.0.1:8000/api/donors/1/eligibility_check/
```

Response if eligible:
```json
{
  "is_eligible": true,
  "message": "Eligible to donate",
  "donation_gap_days": 120
}
```

Response if ineligible (already donated):
```json
{
  "is_eligible": false,
  "message": "Not eligible. Next donation eligible on 2025-06-22 (119 days remaining)",
  "next_eligible_date": "2025-06-22"
}
```

### Record Donation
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

### Get Donation History
```bash
curl http://127.0.0.1:8000/api/donors/1/donation_history/
```

Response:
```json
{
  "donor": { "id": 1, "full_name": "John Doe", ... },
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

Response:
```json
{
  "total_donations": 5,
  "total_units_collected": 5,
  "by_gender": {
    "Male": {"count": 3, "units": 3},
    "Female": {"count": 2, "units": 2}
  }
}
```

---

## Admin Interface

### Donor List View
Shows:
- Name
- Email
- Phone
- **Gender** (new)
- **Weight** (new)
- Blood Type
- **Next Eligible Date** (new)

Can filter by:
- Blood Type
- **Gender** (new)
- Created Date

### Edit Donor
Fields organized into sections:
- Personal Information (name, email, phone, age, gender, weight)
- Medical Information (blood type, last donation, next eligible date)
- Address
- Metadata (created at)

### Donation List
Shows:
- Blood Type
- Units
- Date
- Donor Name
- Status
- Created At

Can filter by:
- Blood Type
- Status
- Date
- **Gender** (new)

---

## Files Modified/Created

### Backend
```
✓ core/models.py (MODIFIED)
✓ core/serializers.py (MODIFIED)
✓ core/views.py (MODIFIED)
✓ core/admin.py (MODIFIED)
✓ core/migrations/0002_donor_gender_weight_and_eligibility.py (NEW)
```

### Frontend
```
✓ donations.html (NEW)
✓ donate.html (MODIFIED)
✓ script.js (MODIFIED)
✓ index.html (MODIFIED)
✓ about.html (MODIFIED)
✓ services.html (MODIFIED)
✓ inventory.html (MODIFIED)
✓ contact.html (MODIFIED)
```

### Documentation
```
✓ FEATURES_UPDATE.md (NEW)
✓ SETUP_AND_TESTING.md (NEW)
✓ IMPLEMENTATION_SUMMARY.md (NEW)
✓ CHANGES_CHECKLIST.md (NEW)
✓ QUICK_REFERENCE.md (THIS FILE - NEW)
```

---

## Setup (5 Minutes)

### 1. Apply Migration
```bash
cd backend
python manage.py migrate
```

### 2. Start Backend
```bash
python manage.py runserver
```

### 3. Test in Browser
```
http://localhost:8000/frontend/donations.html
```

---

## Troubleshooting

### Issue: "Minimum weight requirement is 50 kg"
**Cause:** Donor weight < 50 kg
**Fix:** Update donor weight to >= 50 kg

### Issue: "Donor is not eligible to donate"
**Cause:** Not enough days passed since last donation
**Fix:** Wait until next_eligible_date or change donation date

### Issue: next_eligible_date not updating
**Cause:** Donation status was not "completed"
**Fix:** Ensure status = "completed" when recording donation

### Issue: API returns 404
**Cause:** Backend not running or wrong URL
**Fix:** Start backend: `python manage.py runserver`

---

## Summary

✅ Gender-based donation gaps (90F / 120M)
✅ Automatic next eligible date calculation
✅ Weight validation (50 kg minimum)
✅ Complete donation history tracking
✅ Statistics by gender
✅ Full API integration
✅ Beautiful frontend dashboard
✅ Enhanced admin interface

**Everything is ready to use!**

See SETUP_AND_TESTING.md for detailed testing procedures.
