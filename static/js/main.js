// GenZTheraCare - JavaScript Functions

// Initialize on DOM ready
document.addEventListener('DOMContentLoaded', function() {
    // Auto-hide alerts after 5 seconds
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(function(alert) {
        setTimeout(function() {
            const bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        }, 5000);
    });
    
    // Smooth scroll for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function(e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({ behavior: 'smooth' });
            }
        });
    });
});

// Mood selection
function selectMood(value) {
    document.querySelectorAll('.mood-card').forEach(card => {
        card.classList.remove('selected');
        card.querySelector('input').checked = false;
    });
    const selectedCard = document.querySelector(`input[value="${value}"]`).closest('.mood-card');
    selectedCard.classList.add('selected');
    selectedCard.querySelector('input').checked = true;
}

// Mobile menu toggle
const navbarToggler = document.querySelector('.navbar-toggler');
if (navbarToggler) {
    navbarToggler.addEventListener('click', function() {
        document.getElementById('navbarNav').classList.toggle('show');
    });
}

// Form validation
const forms = document.querySelectorAll('form');
forms.forEach(function(form) {
    form.addEventListener('submit', function(e) {
        if (!form.checkValidity()) {
            e.preventDefault();
            e.stopPropagation();
        }
        form.classList.add('was-validated');
    }, false);
});

// Export for use in other scripts
window.GenZTheraCare = {
    selectMood: selectMood
};
