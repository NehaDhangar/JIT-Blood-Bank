# How to Run Your Blood Bank Project

## 📝 Step-by-Step Instructions

### Step 1: Open First Terminal (For Backend)

1. Press `Windows Key + R`
2. Type: `powershell`
3. Press Enter

Copy and paste this command:
```
cd "c:\Users\nehad\OneDrive\Desktop\nanna\minor project\backend"
python manage.py runserver
```

You should see:
```
Starting development server at http://127.0.0.1:8000/
```

**Leave this terminal open!**

---

### Step 2: Open Second Terminal (For Frontend)

1. Press `Windows Key + R`
2. Type: `powershell`
3. Press Enter

Copy and paste this command:
```
cd "c:\Users\nehad\OneDrive\Desktop\nanna\minor project\frontend"
python serve.py
```

You should see:
```
Frontend server running at http://127.0.0.1:5500/
```

**Leave this terminal open too!**

---

### Step 3: Open Your Browser

1. Open **Chrome**, **Firefox**, or **Edge**
2. Go to: `http://127.0.0.1:5500/index.html`

You should see the blood bank website!

---

## 🧪 Test the System

### Test 1: Check Blood Inventory
- Click "Check Inventory" button or go to: `http://127.0.0.1:5500/inventory.html`
- You should see 8 blood types (O+, O-, A+, A-, B+, B-, AB+, AB-)

### Test 2: Register a Donor
1. Go to: `http://127.0.0.1:5500/donate.html`
2. Fill the "Become a Donor" form:
   - Full Name: `John Doe`
   - Age: `25`
   - Blood Type: `A+`
   - Phone: `+911234567890`
   - Email: `john@example.com`
3. Click "Register"
4. You should see: "Registration successful. Thank you!"

### Test 3: Record a Donation
1. Scroll down to "Quick Donation" form
2. Fill:
   - Blood Type: `A+`
   - Units: `1`
   - Donation Date: (leave blank or pick today)
3. Click "Record Donation"
4. You should see: "Donation recorded. Thank you!"
5. Go back to Inventory page - units should increase!

### Test 4: Admin Panel
1. Go to: `http://127.0.0.1:8000/admin/`
2. Login with:
   - Username: `nehad`
   - Password: (the one you set during setup)
3. You should see your donor and donations records

---

## 🛑 When Done

To stop:
- Press `Ctrl + C` in each terminal

To run again:
- Just follow Steps 1-2 again

---

## ✅ All Working?

If everything works:
- ✅ Website loads
- ✅ Inventory shows blood types
- ✅ Can register a donor
- ✅ Can record donations
- ✅ Inventory updates automatically
- ✅ Data shows in admin panel

Your project is complete and working!

---

## ❌ Problems?

### Problem 1: "Network error. Could not register donor"
- Make sure BOTH terminals are open
- Backend: `http://127.0.0.1:8000/` (Terminal 1)
- Frontend: `http://127.0.0.1:5500/` (Terminal 2)

### Problem 2: "Python not found"
- Install Python from python.org
- Add to PATH

### Problem 3: Port 8000 or 5500 already in use
- Close other applications
- Or use different ports (edit in code)

### Problem 4: Database not working
- Delete `backend/db.sqlite3`
- Run: `python manage.py migrate`
- Run: `python init_db.py`

---

That's it! Your blood bank system is ready to use. 🎉
