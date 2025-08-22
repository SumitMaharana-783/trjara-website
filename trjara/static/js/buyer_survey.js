
// Add smooth scrolling and form validation feedback
document.addEventListener('DOMContentLoaded', function () {
    const form = document.getElementById('bootstrapForm');
    const sections = document.querySelectorAll('.form-section');

    // Add animation delay to sections
    sections.forEach((section, index) => {
        section.style.animationDelay = `${index * 0.1}s`;
    });

    // Form submission handling
    form.addEventListener('submit', function (e) {
        e.preventDefault(); // Prevent default form submission

        const submitBtn = document.querySelector('.submit-btn');
        const originalContent = submitBtn.innerHTML;

        // Show loading state
        submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin me-2"></i>Submitting...';
        submitBtn.disabled = true;

        // Create a hidden iframe to submit the form
        const iframe = document.createElement('iframe');
        iframe.style.display = 'none';
        iframe.name = 'hidden_iframe';
        document.body.appendChild(iframe);

        // Set form target to iframe
        form.target = 'hidden_iframe';

        // Submit the form
        form.submit();

        // Show success modal after a short delay
        setTimeout(() => {
            showSuccessModal();

            // Reset button state
            submitBtn.innerHTML = originalContent;
            submitBtn.disabled = false;

            // Remove iframe
            document.body.removeChild(iframe);
        }, 2000);
    });

    // Add focus effects to form controls
    const formControls = document.querySelectorAll('.form-control, .form-select');
    formControls.forEach(control => {
        control.addEventListener('focus', function () {
            this.parentElement.style.transform = 'scale(1.02)';
        });

        control.addEventListener('blur', function () {
            this.parentElement.style.transform = 'scale(1)';
        });
    });
});

// Show success modal
function showSuccessModal() {
    const modal = document.getElementById('successModal');
    modal.style.display = 'block';

    // Add click outside to close
    modal.addEventListener('click', function (e) {
        if (e.target === modal) {
            closeSuccessModal();
        }
    });

    // Add escape key to close
    document.addEventListener('keydown', function (e) {
        if (e.key === 'Escape') {
            closeSuccessModal();
        }
    });
}

// Close success modal
function closeSuccessModal() {
    const modal = document.getElementById('successModal');
    modal.style.display = 'none';

    // Optional: Reset form after closing modal
    // document.getElementById('bootstrapForm').reset();
}
