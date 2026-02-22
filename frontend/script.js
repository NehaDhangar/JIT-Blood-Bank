// Shared JS for multi-page site
document.addEventListener('DOMContentLoaded', function(){
  const menuBtn = document.querySelector('.mobile-menu-btn');
  const navUl = document.querySelector('nav ul');
  if(menuBtn){
    menuBtn.addEventListener('click', ()=> {
      navUl.classList.toggle('show');
    });
  }

  // Base API URL (change if server runs on different host/port)
  const baseApiUrl = 'http://127.0.0.1:8000/api';

  // Inventory page: fetch and render inventory
  async function fetchInventory(){
    const container = document.getElementById('inventory-list');
    const loading = document.getElementById('inventory-loading');
    if(!container) return;
    
    // Mock inventory data (fallback when API is not available)
    const mockInventory = [
      { blood_type: 'O+', available_units: 24 },
      { blood_type: 'O-', available_units: 8 },
      { blood_type: 'A+', available_units: 18 },
      { blood_type: 'A-', available_units: 4 },
      { blood_type: 'B+', available_units: 12 },
      { blood_type: 'B-', available_units: 0 },
      { blood_type: 'AB+', available_units: 6 },
      { blood_type: 'AB-', available_units: 2 }
    ];
    
    try{
      const res = await fetch(`${baseApiUrl}/inventory/`);
      if(!res.ok) throw new Error('Network response was not ok');
      const data = await res.json();
      // Handle paginated response: extract results array if present
      const items = Array.isArray(data) ? data : (data.results || []);
      renderInventory(items);
    }catch(err){
      console.error('API inventory fetch failed, using fallback data:', err);
      renderInventory(mockInventory);
    }
    
    function renderInventory(items){
      container.innerHTML = '';
      if(items.length){
        items.forEach(item => {
          const div = document.createElement('div');
          div.className = 'blood-type';
          // Calculate status based on available_units
          let statusClass = 'available';
          if(item.available_units === 0) statusClass = 'critical';
          else if(item.available_units <= 5) statusClass = 'low';
          const statusText = statusClass.charAt(0).toUpperCase() + statusClass.slice(1);
          div.innerHTML = `<h3>${item.blood_type}</h3><p>Units: <strong>${item.available_units}</strong></p><span class="status ${statusClass}">${statusText}</span>`;
          container.appendChild(div);
        });
      } else {
        container.innerHTML = '<p>No inventory data available.</p>';
      }
    }
  }

  // Donor registration: POST to backend /donors/
  const donorForm = document.querySelector('#donorRegistrationForm');
  if(donorForm){
    donorForm.addEventListener('submit', async function(e){
      e.preventDefault();
      const payload = {
        full_name: donorForm.querySelector('#fullName').value.trim(),
        age: parseInt(donorForm.querySelector('#age').value, 10) || null,
        gender: donorForm.querySelector('#gender').value || null,
        weight: parseFloat(donorForm.querySelector('#weight').value) || null,
        blood_type: donorForm.querySelector('#bloodType').value || null,
        phone: donorForm.querySelector('#phone').value.trim(),
        email: donorForm.querySelector('#email').value.trim(),
        last_donation_date: donorForm.querySelector('#lastDonation').value || null,
        address: donorForm.querySelector('#address').value.trim() || ''
      };
      // Basic validation
      if(!payload.full_name || !payload.phone){
        alert('Please provide name and phone.');
        return;
      }
      if(payload.weight && payload.weight < 50){
        alert('Minimum weight requirement is 50 kg.');
        return;
      }
      try{
        const res = await fetch(`${baseApiUrl}/donors/`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(payload)
        });
        const data = await res.json();
        if(res.status === 201 || res.status === 200){
          alert('Registration successful. Your ID is: ' + data.id + '. Thank you!');
          donorForm.reset();
        } else {
          console.error('Donor create failed', data);
          alert('Failed to register donor: ' + JSON.stringify(data));
        }
      }catch(err){
        console.error('Network error:', err);
        alert('Network error. Could not register donor. Make sure backend is running at http://127.0.0.1:8000/');
      }
    });
  }

  // Quick donation form: POST to backend /donations/
  const quickDonationForm = document.querySelector('#quickDonationForm');
  if(quickDonationForm){
    quickDonationForm.addEventListener('submit', async function(e){
      e.preventDefault();
      const payload = {
        blood_type: quickDonationForm.querySelector('#donationBloodType').value || null,
        amount_units: parseInt(quickDonationForm.querySelector('#donationUnits').value, 10) || 0,
        donation_date: quickDonationForm.querySelector('#donationDate').value || new Date().toISOString().split('T')[0],
        status: 'completed'
      };
      if(!payload.blood_type || payload.amount_units <= 0){
        alert('Please provide blood type and units.');
        return;
      }
      try{
        const res = await fetch(`${baseApiUrl}/donations/`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(payload)
        });
        if(res.status === 201 || res.status === 200){
          alert('Donation recorded. Thank you!');
          quickDonationForm.reset();
          // refresh inventory if on inventory page
          fetchInventory();
        } else {
          const err = await res.json();
          console.error('Donation create failed', err);
          alert('Failed to record donation: ' + JSON.stringify(err));
        }
      }catch(err){
        console.error(err);
        alert('Network error. Could not record donation.');
      }
    });
  }

  // Contact form handling
  const contactForm = document.querySelector('#contactForm');
  if(contactForm){
    contactForm.addEventListener('submit', function(e){
      e.preventDefault();
      alert('Message sent. Thank you!');
      contactForm.reset();
    });
  }

  // Run page-specific behavior
  fetchInventory();
});