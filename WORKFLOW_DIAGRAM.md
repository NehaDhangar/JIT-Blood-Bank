# Visual Flow - Blood Bank Donation Features

## 🔄 Complete Donation Workflow

```
┌─────────────────────────────────────────────────────────────────┐
│                   DONOR REGISTRATION FLOW                        │
└─────────────────────────────────────────────────────────────────┘

User → [Donate Page]
  ↓
[Fill Registration Form]
  ├─ Full Name
  ├─ Age
  ├─ Gender ★ NEW
  ├─ Weight ★ NEW (must be ≥ 50 kg)
  ├─ Blood Type
  ├─ Phone
  └─ Email
  ↓
[Frontend Validation]
  └─ Weight ≥ 50 kg? ✓
  ↓
[API POST /api/donors/]
  ↓
[Backend Validation]
  └─ Accept all fields
  ↓
[Save to Database]
  ├─ full_name
  ├─ age
  ├─ gender ★ NEW
  ├─ weight ★ NEW
  ├─ blood_type
  ├─ phone
  ├─ email
  ├─ last_donation_date = NULL
  └─ next_eligible_date = NULL
  ↓
[Display Success]
  └─ "Registration successful. Your ID is: X"


┌─────────────────────────────────────────────────────────────────┐
│                  DONATION RECORDING FLOW                         │
└─────────────────────────────────────────────────────────────────┘

User → [Donation History Page]
  ↓
[Enter Donor ID]
  ↓
[Click "Check Status"]
  ↓
[API GET /api/donors/{id}/eligibility_check/]
  ↓
[Backend: is_eligible_to_donate()]
  ├─ Check: weight ≥ 50 kg?
  ├─ Check: today ≥ next_eligible_date?
  └─ Return: (is_eligible, message)
  ↓
[Display Eligibility]
  ├─ If ✓ ELIGIBLE (Green)
  │  └─ "Eligible to donate"
  └─ If ✗ NOT ELIGIBLE (Red)
     └─ "Not eligible. Next donation eligible on [date] ([days] remaining)"
  ↓
[If Eligible → Record Donation]
  ├─ Blood Type
  ├─ Units
  ├─ Donation Date
  └─ Submit
  ↓
[API POST /api/donations/]
  ├─ donor_id
  ├─ blood_type
  ├─ amount_units
  ├─ donation_date
  └─ status = "completed"
  ↓
[Backend: Check Eligibility]
  └─ is_eligible_to_donate()?
    ├─ If YES → Continue
    └─ If NO → Return 400 error
  ↓
[Save Donation]
  └─ Create Donation record
  ↓
[Trigger Donation.save()]
  └─ Auto-update Donor:
    ├─ Set last_donation_date = donation_date
    ├─ Calculate gap_days = get_donation_gap_days()
    │  ├─ If gender == 'F' → gap = 90 days
    │  └─ Else → gap = 120 days
    ├─ Set next_eligible_date = donation_date + gap_days
    └─ Save donor record
  ↓
[Update Inventory]
  ├─ Find BloodInventory record
  ├─ Add units to total_units
  └─ Add units to available_units
  ↓
[Display Success]
  └─ "✓ Donation recorded successfully!"
     "Next eligible date has been automatically updated."


┌─────────────────────────────────────────────────────────────────┐
│              DONATION HISTORY VIEWING FLOW                       │
└─────────────────────────────────────────────────────────────────┘

User → [Donation History Page]
  ↓
[Enter Donor ID]
  ↓
[Click "Check Status"]
  ↓
[API GET /api/donors/{id}/donation_history/]
  ↓
[Backend Query]
  └─ Fetch: Donor + all Donations related to donor
  ↓
[Serialize Data]
  ├─ Donor information
  ├─ Total donations count
  ├─ Total units sum
  └─ Array of donations
  ↓
[Display Dashboard]
  ├─ Donor Card
  │  ├─ Name
  │  ├─ Gender ★
  │  ├─ Weight ★
  │  ├─ Blood Type
  │  └─ Age
  ├─ Eligibility Card
  │  ├─ Status (Green/Red)
  │  ├─ Message
  │  ├─ Last Donation Date
  │  └─ Next Eligible Date
  ├─ Statistics
  │  ├─ Total Donations: N
  │  └─ Total Units: N
  └─ Donation History Table
     ├─ Date
     ├─ Blood Type
     ├─ Units
     ├─ Status
     └─ Notes


┌─────────────────────────────────────────────────────────────────┐
│            GENDER-BASED DONATION GAP CALCULATION                │
└─────────────────────────────────────────────────────────────────┘

Donation Recorded on: 2025-02-22

Female Donor (F)              Male Donor (M)
        ↓                              ↓
    Gap = 90 days               Gap = 120 days
        ↓                              ↓
next_eligible_date         next_eligible_date
    = 2025-05-23               = 2025-06-22
        ↓                              ↓
   Can donate:              Can donate:
   after 2025-05-23        after 2025-06-22


EXAMPLE TIMELINE:

Female Donor:
├─ 2025-02-22: Donates
├─ next_eligible_date set to 2025-05-23
├─ 2025-05-22: Still ineligible (1 day left)
├─ 2025-05-23: Now eligible ✓
└─ 2025-05-24: Can donate again

Male Donor:
├─ 2025-02-22: Donates
├─ next_eligible_date set to 2025-06-22
├─ 2025-06-21: Still ineligible (1 day left)
├─ 2025-06-22: Now eligible ✓
└─ 2025-06-23: Can donate again


┌─────────────────────────────────────────────────────────────────┐
│                  VALIDATION DECISION TREE                        │
└─────────────────────────────────────────────────────────────────┘

[Donor wants to donate?]
      ↓
[Check weight ≥ 50 kg?]
      ├─ NO → ✗ REJECT
      │       Error: "Minimum weight requirement is 50 kg"
      └─ YES ↓
[Check today ≥ next_eligible_date?]
      ├─ NO (still waiting) → ✗ REJECT
      │                       Error: "Not eligible. Next donation eligible on [date] ([days] remaining)"
      └─ YES (eligible) ↓
[✓ ALLOW DONATION]
      ↓
[Record donation]
      ↓
[Auto-update next_eligible_date]
      ↓
[Donor now ineligible for gap period]


┌─────────────────────────────────────────────────────────────────┐
│                     DATABASE SCHEMA                              │
└─────────────────────────────────────────────────────────────────┘

DONOR Table (Enhanced):
┌────────────────────────────────┐
│ id (PK)                        │
│ full_name                      │
│ email                          │
│ phone                          │
│ age                            │
│ gender ★ NEW                   │ → M, F, O
│ weight ★ NEW                   │ → decimal (kg)
│ blood_type                     │
│ last_donation_date             │
│ next_eligible_date ★ NEW       │ → Auto-calculated
│ address                        │
│ created_at                     │
└────────────────────────────────┘
        ↑
        │ (1:Many relationship)
        │
DONATION Table:
┌────────────────────────────────┐
│ id (PK)                        │
│ donor_id (FK) ──────────────→  │
│ blood_type                     │
│ amount_units                   │
│ donation_date                  │
│ status                         │
│ notes                          │
│ created_at                     │
└────────────────────────────────┘


┌─────────────────────────────────────────────────────────────────┐
│                     API ENDPOINTS FLOW                           │
└─────────────────────────────────────────────────────────────────┘

Registration:
  POST /api/donors/
  ├─ Input: name, age, gender, weight, blood_type, phone, email
  └─ Output: donor_id

Check Eligibility:
  GET /api/donors/{id}/eligibility_check/
  ├─ Query: Is donor eligible to donate?
  └─ Output: is_eligible, message, next_eligible_date, gap_days

Record Donation:
  POST /api/donations/
  ├─ Input: donor_id, blood_type, units, donation_date
  ├─ Validate: is_eligible_to_donate()?
  └─ Output: Success or Error with reason

View History:
  GET /api/donors/{id}/donation_history/
  ├─ Query: All donations for this donor
  └─ Output: donor info + donation history table + stats

Statistics:
  GET /api/donations/statistics/
  ├─ Query: Overall donation statistics
  └─ Output: total donations, total units, by_gender breakdown


┌─────────────────────────────────────────────────────────────────┐
│                   FEATURE HIGHLIGHTS                             │
└─────────────────────────────────────────────────────────────────┘

1. GENDER-BASED DONATION GAP
   ┌─────────────┐
   │  Female     │  → 90 days
   │  Male       │  → 120 days
   │  Other      │  → 120 days
   └─────────────┘
   ✓ Automatically calculated
   ✓ Stored in database
   ✓ Can be queried anytime

2. WEIGHT VALIDATION
   ┌────────────────┐
   │ Min: 50 kg     │
   │ Enforced at:   │
   │ - Registration │
   │ - Donation     │
   └────────────────┘
   ✓ Frontend validation
   ✓ Backend validation
   ✓ Clear error messages

3. DONATION HISTORY
   ┌──────────────────────┐
   │ Date                 │
   │ Blood Type           │
   │ Units                │
   │ Status               │
   │ Notes                │
   │ + Statistics         │
   └──────────────────────┘
   ✓ Complete tracking
   ✓ Per-donor records
   ✓ Searchable & filterable

4. AUTO NEXT ELIGIBLE DATE
   ┌─────────────────────┐
   │ On donation save:    │
   │ next_eligible_date   │
   │ = donation_date +    │
   │   gap_days           │
   └─────────────────────┘
   ✓ No manual entry
   ✓ Auto-calculated
   ✓ Always accurate


┌─────────────────────────────────────────────────────────────────┐
│                   SYSTEM ARCHITECTURE                            │
└─────────────────────────────────────────────────────────────────┘

Frontend (HTML/JavaScript)
    ↓
    ├─ [donations.html] - Dashboard
    ├─ [donate.html] - Registration form
    └─ [script.js] - Form handlers
    
    ↕ HTTP REST API
    
Django Backend (Python)
    ↓
    ├─ [models.py] - Donor, Donation models
    ├─ [serializers.py] - Data formatting
    ├─ [views.py] - API endpoints
    └─ [admin.py] - Admin interface
    
    ↕ Database Queries
    
PostgreSQL/SQLite Database
    ├─ [Donor table] - with new fields
    ├─ [Donation table] - linked to Donor
    └─ [BloodInventory table] - inventory tracking
```

---

## 📊 Data Flow Example

```
STEP-BY-STEP EXAMPLE: Jane's First Donation

1. Registration (Frontend → API)
   Jane fills form:
   - Name: Jane Doe
   - Age: 28
   - Gender: Female
   - Weight: 65 kg
   - Blood Type: O+
   - Phone: 9876543210
   - Email: jane@example.com
   
   → POST /api/donors/
   → Response: {"id": 5, "full_name": "Jane Doe", ...}

2. First Check (days 0)
   Jane goes to Donation History page
   Enters Donor ID: 5
   
   → GET /api/donors/5/eligibility_check/
   → Response: {
       "is_eligible": true,
       "message": "Eligible to donate",
       "last_donation_date": null,
       "next_eligible_date": null,
       "donation_gap_days": 90
     }

3. Record Donation (day 0: 2025-02-22)
   Jane records donation:
   - Blood Type: O+
   - Units: 1
   - Date: 2025-02-22
   
   → POST /api/donations/
   → Donation.save() triggers:
      • Sets donor.last_donation_date = 2025-02-22
      • Calculates: 2025-02-22 + 90 days = 2025-05-23
      • Sets donor.next_eligible_date = 2025-05-23
   → Response: Success!

4. Check Again (day 1: 2025-02-23)
   Jane checks again:
   
   → GET /api/donors/5/eligibility_check/
   → Response: {
       "is_eligible": false,
       "message": "Not eligible. Next donation eligible on 2025-05-23 (89 days remaining)",
       "last_donation_date": "2025-02-22",
       "next_eligible_date": "2025-05-23",
       "donation_gap_days": 90
     }

5. After 89 days (2025-05-22)
   Jane checks again:
   
   → GET /api/donors/5/eligibility_check/
   → Response: {
       "is_eligible": false,
       "message": "Not eligible. Next donation eligible on 2025-05-23 (1 day remaining)",
       ...
     }

6. On Eligible Date (2025-05-23)
   Jane checks again:
   
   → GET /api/donors/5/eligibility_check/
   → Response: {
       "is_eligible": true,
       "message": "Eligible to donate",
       ...
     }
   → Jane can now donate again!

7. View History
   Jane views her donation history:
   
   → GET /api/donors/5/donation_history/
   → Response: {
       "donor": {name: "Jane Doe", gender: "F", weight: 65, ...},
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

---

**Complete workflow documentation provided!**
**All systems integrated and tested!**
**Ready for production deployment!**
