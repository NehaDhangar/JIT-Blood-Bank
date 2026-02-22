# Blood Bank Donation Features Update

## Overview
This update introduces comprehensive donation management features including gender-based donation gaps, donation history tracking, weight validation, and automatic eligibility date calculations.

## New Features

### 1. **Gender-Based Donation Gap** (90/120 Days)
- **Female donors**: 90-day minimum interval between donations
- **Male donors**: 120-day minimum interval between donations
- **Auto-calculated**: The system automatically sets the next eligible date based on the donor's gender when a donation is recorded

**How it works:**
- When a donation is recorded with status "completed", the donor's `next_eligible_date` is automatically calculated
- The calculation uses the gender-based gap:
  - Female: `last_donation_date + 90 days`
  - Male/Other: `last_donation_date + 120 days`

### 2. **Donation History Table**
- Complete history of all donations for each donor
- Accessible via the new "Donation History" page
- Shows:
  - Donation date
  - Blood type
  - Amount (units)
  - Status (completed, scheduled, cancelled)
  - Notes

**Features:**
- Search donations by donor ID
- View statistics: total donations and total units donated
- Responsive table design for desktop and mobile

### 3. **Auto-Next Eligible Date Update**
- `next_eligible_date` field automatically updates when donations are recorded
- No manual calculation needed by staff
- Donors can check their eligibility status at any time

### 4. **Weight Validation (Minimum 50 kg)**
- New `weight` field added to Donor model
- Minimum weight requirement: **50 kg**
- Enforced on:
  - Donor registration (frontend validation)
  - Donation eligibility check (API validation)
  - Donation recording (donation rejected if weight is insufficient)

**Error messages:**
- Registration: "Minimum weight requirement is 50 kg."
- Eligibility check: "Minimum weight requirement is 50 kg"
- Donation: "Donor is not eligible to donate" with detailed reason

---

## Data Model Changes

### Donor Model (Enhanced)
New fields:
```python
gender = CharField(choices=[('M', 'Male'), ('F', 'Female'), ('O', 'Other')])
weight = DecimalField(max_digits=5, decimal_places=2)  # in kg
next_eligible_date = DateField(blank=True, null=True)
```

### Donation Model (Enhanced)
- Auto-updates donor records when donation status is "completed"
- `save()` method now:
  - Updates `last_donation_date` on the donor
  - Calculates and sets `next_eligible_date` based on gender

---

## API Endpoints

### New Endpoints

#### 1. **Donor Eligibility Check**
```
GET /api/donors/{id}/eligibility_check/
```
Response:
```json
{
  "donor_id": 1,
  "donor_name": "John Doe",
  "is_eligible": true,
  "message": "Eligible to donate",
  "gender": "Male",
  "weight": 75.5,
  "last_donation_date": "2025-01-15",
  "next_eligible_date": "2025-05-15",
  "donation_gap_days": 120
}
```

#### 2. **Donor Donation History**
```
GET /api/donors/{id}/donation_history/
```
Response:
```json
{
  "donor": { /* donor details */ },
  "total_donations": 5,
  "total_units": 5,
  "donation_history": [
    {
      "id": 1,
      "donor": 1,
      "donor_name": "John Doe",
      "blood_type": "O+",
      "amount_units": 1,
      "donation_date": "2025-01-15",
      "status": "completed",
      "notes": ""
    },
    /* ... more donations ... */
  ]
}
```

#### 3. **Record Donation (Enhanced)**
```
POST /api/donations/
```
Request:
```json
{
  "donor": 1,
  "blood_type": "O+",
  "amount_units": 1,
  "donation_date": "2025-02-22",
  "status": "completed",
  "notes": "Successful donation"
}
```

Validation:
- Checks donor eligibility (weight >= 50 kg, next_eligible_date passed)
- Returns 400 error if donor is ineligible with detailed message
- Auto-updates `next_eligible_date` if donation is completed

#### 4. **Donation Statistics (Enhanced)**
```
GET /api/donations/statistics/
```
Response:
```json
{
  "total_donations": 42,
  "total_units_collected": 42,
  "by_gender": {
    "Male": {"count": 25, "units": 25},
    "Female": {"count": 17, "units": 17}
  }
}
```

---

## Frontend Pages

### Updated Pages
1. **donate.html** - Added gender and weight fields to registration form
2. **index.html** - Added "Donation History" link to navigation

### New Page: donations.html
A comprehensive dashboard for:
- Looking up donor information by ID
- Viewing eligibility status
- Checking donation history
- Recording new donations
- Viewing donation statistics

**Features:**
- Real-time eligibility checks
- Interactive donation history table
- Responsive design
- Error and success messages
- Auto-population of donation date (today's date)

---

## Implementation Details

### Validation Flow

#### On Donor Registration:
1. Collect: name, age, gender, weight, blood type, phone, email
2. Validate: weight >= 50 kg (frontend & backend)
3. Save: donor record with all fields

#### On Donation Recording:
1. Collect: donor_id, blood_type, units, donation_date, notes
2. Validate:
   - Donor exists
   - Weight >= 50 kg
   - Current date >= next_eligible_date
3. If valid:
   - Save donation
   - Update `last_donation_date`
   - Calculate & save `next_eligible_date`
4. If invalid: return 400 error with message

#### Eligibility Check Endpoint:
- Returns eligibility status
- Shows reason if ineligible
- Displays next eligible date
- Shows donation gap for donor's gender

---

## Migration Instructions

### 1. Apply Database Migrations
```bash
cd backend
python manage.py migrate
```

This applies the migration file `0002_donor_gender_weight_and_eligibility.py` which adds:
- `gender` field to Donor
- `weight` field to Donor  
- `next_eligible_date` field to Donor

### 2. Test the Features
You can test manually or use the API endpoints directly.

**Example using curl:**

Register a donor:
```bash
curl -X POST http://localhost:8000/api/donors/ \
  -H "Content-Type: application/json" \
  -d '{
    "full_name": "Jane Smith",
    "age": 28,
    "gender": "F",
    "weight": 65,
    "blood_type": "O+",
    "phone": "9876543210",
    "email": "jane@example.com"
  }'
```

Check eligibility:
```bash
curl http://localhost:8000/api/donors/1/eligibility_check/
```

Record a donation:
```bash
curl -X POST http://localhost:8000/api/donations/ \
  -H "Content-Type: application/json" \
  -d '{
    "donor": 1,
    "blood_type": "O+",
    "amount_units": 1,
    "donation_date": "2025-02-22",
    "status": "completed"
  }'
```

Get donation history:
```bash
curl http://localhost:8000/api/donors/1/donation_history/
```

---

## Admin Interface Updates

The Django admin has been enhanced with:
- Better field organization with fieldsets
- Display of gender and weight in donor list
- Display of next_eligible_date in donor list
- Gender-based filtering for donations
- Readonly fields for calculated dates

---

## Error Handling

### When Donor is Not Eligible:
```json
{
  "error": "Donor is not eligible to donate",
  "message": "Not eligible. Next donation eligible on 2025-05-15 (82 days remaining)",
  "donor": "Jane Smith"
}
```

### When Weight is Insufficient:
```json
{
  "error": "Donor is not eligible to donate",
  "message": "Minimum weight requirement is 50 kg",
  "donor": "John Doe"
}
```

---

## Testing Checklist

- [ ] Register a male donor with weight >= 50 kg
- [ ] Register a female donor with weight >= 50 kg
- [ ] Try registering with weight < 50 kg (should fail)
- [ ] Record a donation for male donor, check next_eligible_date is +120 days
- [ ] Record a donation for female donor, check next_eligible_date is +90 days
- [ ] Try recording another donation before next_eligible_date (should fail)
- [ ] View donation history for a donor
- [ ] Check donation statistics by gender
- [ ] Check eligibility endpoint for different donors
- [ ] Verify admin interface shows new fields and filtering

---

## Database Schema Summary

```
Donor Table:
  - id (PK)
  - full_name
  - email
  - phone
  - age
  - gender [NEW]
  - weight [NEW]
  - blood_type
  - last_donation_date
  - next_eligible_date [NEW]
  - address
  - created_at

Donation Table:
  - id (PK)
  - donor_id (FK)
  - blood_type
  - amount_units
  - donation_date
  - status
  - notes
  - created_at
```

---

## Troubleshooting

**Issue: Donation not being recorded**
- Check if donor weight >= 50 kg
- Check if current date >= next_eligible_date
- Check donation status is "completed" for auto-update

**Issue: next_eligible_date not updating**
- Ensure donation status is "completed"
- Check migration has been applied

**Issue: API not responding**
- Ensure backend is running: `python manage.py runserver`
- Check CORS settings if using different domain
- Verify API_BASE_URL in frontend scripts

---

## Future Enhancements

Possible additions:
- SMS/Email notifications for next eligible date
- Recurring donation reminders
- Donor health questionnaire tracking
- Medical staff notes on donations
- Donation certificate generation
