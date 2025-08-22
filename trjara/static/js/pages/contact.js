// Contact form Js
document.addEventListener('DOMContentLoaded', function () {
  const contactForm = document.getElementById('contactForm');
  const submitBtn = document.getElementById('contactSubmitBtn');

  if (contactForm && submitBtn) {
    contactForm.addEventListener('submit', function (e) {
      e.preventDefault();

      // Show loader and disable button
      submitBtn.disabled = true;
      submitBtn.querySelector('.submit-text').textContent = 'Sending...';
      submitBtn.querySelector('.spinner-border').classList.remove('d-none');

      const data = {
        name: contactForm.name.value,
        email: contactForm.email.value,
        phone: contactForm.phone.value,
        message: contactForm.message.value,
      };

      fetch('/api/submit-contact/', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'X-CSRFToken': getCookie('csrftoken'),
        },
        body: JSON.stringify(data)
      })
        .then(res => res.json())
        .then(res => {
          if (res.success) {
            contactForm.reset();
            const thankYouModal = new bootstrap.Modal(document.getElementById('thankYouModal'));
            thankYouModal.show();
          } else {
            alert('Error: ' + JSON.stringify(res.errors));
          }
        })
        .catch(() => {
          alert('Something went wrong while sending your message.');
        })
        .finally(() => {
          // Reset button state
          submitBtn.disabled = false;
          submitBtn.querySelector('.submit-text').textContent = 'Send your Message';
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