
// ✅ Set max date for DOB field (18 years ago from today)
const today = new Date();
const eighteenYearsAgo = new Date(today.getFullYear() - 18, today.getMonth(), today.getDate());
const maxDate = eighteenYearsAgo.toISOString().split('T')[0];
document.getElementById('id_dob').setAttribute('max', maxDate);

//--------------------------------------------- Delivery Partner form Ajax based JS ---------------------------------------------//
document.addEventListener('DOMContentLoaded', function () {
  const deliveryForm = document.querySelector('#deliveryPartnerModal form');
  const submitBtn = document.querySelector('#deliverySubmitBtn');

  if (deliveryForm && submitBtn) {
    deliveryForm.addEventListener('submit', function (e) {
      e.preventDefault();

      // Show loading state
      submitBtn.disabled = true;
      submitBtn.querySelector('.submit-text').textContent = 'Submitting...';
      submitBtn.querySelector('.spinner-border').classList.remove('d-none');

      const data = {
        name: deliveryForm.name.value,
        phone: deliveryForm.phone.value,
        email: deliveryForm.email.value,
        dob: deliveryForm.dob.value,
        gender: deliveryForm.gender.value,
        address: deliveryForm.address.value,
        city: deliveryForm.city.value,
        pincode: deliveryForm.pincode.value,
        has_license: deliveryForm.has_license.value,
        vehicle: deliveryForm.vehicle.value,
      };

      fetch('/api/submit-delivery-partner/', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'X-CSRFToken': getCookie('csrftoken')
        },
        body: JSON.stringify(data)
      })
        .then(res => res.json())
        .then(res => {
          if (res.success) {
            deliveryForm.reset();

            const deliveryModalEl = document.getElementById('deliveryPartnerModal');
            const deliveryModal = bootstrap.Modal.getInstance(deliveryModalEl);
            deliveryModal.hide();

            deliveryModalEl.addEventListener('hidden.bs.modal', function () {
              const thankYouModal = new bootstrap.Modal(document.getElementById('thankYouModal'));
              thankYouModal.show();
            }, { once: true });
          } else {
            alert('Error: ' + JSON.stringify(res.errors));
          }
        })
        .catch(err => {
          alert('Something went wrong!');
        })
        .finally(() => {
          // Restore button state
          submitBtn.disabled = false;
          submitBtn.querySelector('.submit-text').textContent = 'Submit Application';
          submitBtn.querySelector('.spinner-border').classList.add('d-none');
        });
    });
  }

  // ✅ CSRF token helper
  function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
      const cookies = document.cookie.split(';');
      for (let i = 0; i < cookies.length; i++) {
        const cookie = cookies[i].trim();
        if (cookie.substring(0, name.length + 1) === (name + '=')) {
          cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
          break;
        }
      }
    }
    return cookieValue;
  }
});



//--------------------------------------------- Shop Owner form Ajax based JS ---------------------------------------------//
document.addEventListener('DOMContentLoaded', function () {
  const shopForm = document.querySelector('#shopOwnerModal form');
  const submitBtn = document.querySelector('#shopSubmitBtn');

  if (shopForm && submitBtn) {
    shopForm.addEventListener('submit', function (e) {
      e.preventDefault();

      // Show loader
      submitBtn.disabled = true;
      submitBtn.querySelector('.submit-text').textContent = 'Submitting...';
      submitBtn.querySelector('.spinner-border').classList.remove('d-none');

      const data = {
        name: shopForm.owner_name.value,
        phone: shopForm.phone.value,
        email: shopForm.email.value,
        shop_name: shopForm.shop_name.value,
        address: shopForm.address.value,
        city: shopForm.city.value,
        pincode: shopForm.pincode.value,
        shop_category: shopForm.shop_category.value,
        id_proof: shopForm.id_proof.value,
        shop_docs: shopForm.shop_docs.value,
      };

      fetch('/api/submit-shop-owner/', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'X-CSRFToken': getCookie('csrftoken')
        },
        body: JSON.stringify(data)
      })
      .then(res => res.json())
      .then(res => {
        if (res.success) {
          const shopModal = bootstrap.Modal.getInstance(document.getElementById('shopOwnerModal'));
          if (shopModal) shopModal.hide();
          shopForm.reset();

          const thankYouModal = new bootstrap.Modal(document.getElementById('thankYouModal'));
          thankYouModal.show();
        } else {
          alert('Error: ' + JSON.stringify(res.errors));
        }
      })
      .catch(() => {
        alert('Something went wrong!');
      })
      .finally(() => {
        // Reset button
        submitBtn.disabled = false;
        submitBtn.querySelector('.submit-text').textContent = 'Submit Application';
        submitBtn.querySelector('.spinner-border').classList.add('d-none');
      });
    });
  }

  function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
      const cookies = document.cookie.split(';');
      for (let i = 0; i < cookies.length; i++) {
        const cookie = cookies[i].trim();
        if (cookie.substring(0, name.length + 1) === (name + '=')) {
          cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
          break;
        }
      }
    }
    return cookieValue;
  }
});


//--------------------------------------------- Customers/User form Ajax based JS ---------------------------------------------//
document.addEventListener('DOMContentLoaded', function () {
  const userForm = document.querySelector('#userModal form');
  const submitBtn = document.querySelector('#userSubmitBtn');

  if (userForm && submitBtn) {
    userForm.addEventListener('submit', function (e) {
      e.preventDefault();

      // Hide and clear any previous errors
      const errorBox = document.getElementById('userFormError');
      errorBox.classList.add('d-none');
      errorBox.innerHTML = '';

      // Disable button + show spinner
      submitBtn.disabled = true;
      submitBtn.querySelector('.submit-text').textContent = 'Submitting...';
      submitBtn.querySelector('.spinner-border').classList.remove('d-none');

      const data = {
        name: userForm.name.value,
        email: userForm.email.value,
        phone: userForm.phone.value,
        gender: userForm.user_gender.value,
      };

      fetch('/api/submit-app-user/', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'X-CSRFToken': getCookie('csrftoken')
        },
        body: JSON.stringify(data)
      })
        .then(res => res.json())
        .then(res => {
          errorBox.classList.add('d-none');
          errorBox.innerHTML = '';

          if (res.success) {
            const userModal = bootstrap.Modal.getInstance(document.getElementById('userModal'));
            userModal.hide();

            userForm.reset();
            const thankYouModal = new bootstrap.Modal(document.getElementById('thankYouModal'));
            thankYouModal.show();
          } else {
            // Show error messages inside the modal
            let errorHTML = '<ul class="mb-0">';
            if (res.errors) {
              for (const key in res.errors) {
                if (res.errors.hasOwnProperty(key)) {
                  errorHTML += `<li><strong>${key}:</strong> ${res.errors[key]}</li>`;
                }
              }
            } else {
              errorHTML += '<li>Unknown error occurred. Please try again.</li>';
            }
            errorHTML += '</ul>';

            errorBox.innerHTML = errorHTML;
            errorBox.classList.remove('d-none');

            // Scroll modal to top so error is visible
            document.querySelector('#userModal .modal-body').scrollTop = 0;
          }
        })
        .catch(err => {
          errorBox.innerHTML = 'Something went wrong. Please try again.';
          errorBox.classList.remove('d-none');
          document.querySelector('#userModal .modal-body').scrollTop = 0;
        })
        .finally(() => {
          // Restore button state
          submitBtn.disabled = false;
          submitBtn.querySelector('.submit-text').textContent = 'Submit Application';
          submitBtn.querySelector('.spinner-border').classList.add('d-none');
        });
    });
  }

  function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
      const cookies = document.cookie.split(';');
      for (let i = 0; i < cookies.length; i++) {
        const cookie = cookies[i].trim();
        if (cookie.substring(0, name.length + 1) === (name + '=')) {
          cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
          break;
        }
      }
    }
    return cookieValue;
  }
});
