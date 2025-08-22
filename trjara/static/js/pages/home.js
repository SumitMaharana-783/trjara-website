// Wait for DOM to be fully loaded
document.addEventListener('DOMContentLoaded', function() {
    console.log('DOM loaded - initializing animations');
    
    // Initialize animations immediately
    initializeAnimations();
    
    // Add button click handler
    setupButtonHandlers();
    
    // Add hover effects for floating items
    setupHoverEffects();
    
    // Add click handlers for category items
    setupCategoryClickHandlers();
});

/**
 * Initialize entrance animations for floating items
 */
function initializeAnimations() {
    const floatingItems = document.querySelectorAll('.floating-item');
    console.log('Found floating items:', floatingItems.length);
    
    // Make items visible immediately and then animate them
    floatingItems.forEach((item, index) => {
        const delay = item.getAttribute('data-delay') || (index * 200);
        
        // Make visible immediately
        item.style.opacity = '1';
        item.style.transform = 'translateY(0)';
        
        // Add animate class with delay for entrance effect
        setTimeout(() => {
            item.classList.add('animate');
            console.log('Animated item:', index);
        }, parseInt(delay));
    });
}

/**
 * Setup button click handlers
 */
// function setupButtonHandlers() {
//     const exploreBtn = document.getElementById('exploreBtn');
    
//     if (exploreBtn) {
//         exploreBtn.addEventListener('click', function(e) {
//             e.preventDefault();
            
//             // Add click animation
//             this.style.transform = 'scale(0.95)';
//             setTimeout(() => {
//                 this.style.transform = 'scale(1)';
//             }, 150);

//             // Scroll to "Become a Partner" section
//             const targetSection = document.getElementById('become-partner');
//             if (targetSection) {
//                 targetSection.scrollIntoView({ behavior: 'smooth' });
//             }

//             console.log('Explore Collection clicked!');
//         });

//         // Add ripple effect if defined elsewhere
//         exploreBtn.addEventListener('mousedown', createRipple);
//     }
// }

/**
 * Create ripple effect on button click
 */
function createRipple(event) {
    const button = event.currentTarget;
    const circle = document.createElement('span');
    const diameter = Math.max(button.clientWidth, button.clientHeight);
    const radius = diameter / 2;
    
    circle.style.width = circle.style.height = `${diameter}px`;
    circle.style.left = `${event.clientX - button.offsetLeft - radius}px`;
    circle.style.top = `${event.clientY - button.offsetTop - radius}px`;
    circle.classList.add('ripple');
    
    const ripple = button.getElementsByClassName('ripple')[0];
    if (ripple) {
        ripple.remove();
    }
    
    button.appendChild(circle);
    
    // Add ripple styles if not already added
    if (!document.getElementById('ripple-styles')) {
        const style = document.createElement('style');
        style.id = 'ripple-styles';
        style.textContent = `
            .ripple {
                position: absolute;
                border-radius: 50%;
                background-color: rgba(255, 255, 255, 0.3);
                transform: scale(0);
                animation: ripple-animation 0.6s linear;
                pointer-events: none;
            }
            
            @keyframes ripple-animation {
                to {
                    transform: scale(4);
                    opacity: 0;
                }
            }
        `;
        document.head.appendChild(style);
    }
}

/**
 * Setup hover effects for interactive elements
 */
function setupHoverEffects() {
    const categoryCards = document.querySelectorAll('.category-card');
    
    categoryCards.forEach(card => {
        card.addEventListener('mouseenter', function() {
            this.style.transform = 'scale(1.1) rotate(2deg)';
            this.style.transition = 'transform 0.3s ease';
            this.style.zIndex = '200';
        });
        
        card.addEventListener('mouseleave', function() {
            this.style.transform = 'scale(1) rotate(0deg)';
            this.style.zIndex = '100';
        });
    });
}

/**
 * Setup click handlers for category items
 */
function setupCategoryClickHandlers() {
    const floatingItems = document.querySelectorAll('.floating-item');
    
    floatingItems.forEach((item, index) => {
        item.addEventListener('click', function(e) {
            e.preventDefault();
            
            const categoryName = this.querySelector('img').alt;
            console.log('Category clicked:', categoryName);
            
            // Add click animation
            const card = this.querySelector('.category-card');
            card.style.transform = 'scale(0.9)';
            
            setTimeout(() => {
                card.style.transform = 'scale(1.1) rotate(2deg)';
            }, 100);
            
            // Add your category navigation logic here
            // Example: window.location.href = `/category/${categoryName.toLowerCase()}`;
        });
    });
}

/**
 * Add touch support for mobile devices
 */
function setupTouchSupport() {
    const floatingItems = document.querySelectorAll('.floating-item');
    
    floatingItems.forEach(item => {
        item.addEventListener('touchstart', function(e) {
            e.preventDefault();
            const card = this.querySelector('.category-card');
            card.style.transform += ' scale(1.05)';
        });
        
        item.addEventListener('touchend', function(e) {
            e.preventDefault();
            const card = this.querySelector('.category-card');
            card.style.transform = card.style.transform.replace(' scale(1.05)', '');
        });
    });
}

/**
 * Performance optimization: Debounce function
 */
function debounce(func, wait, immediate) {
    let timeout;
    return function executedFunction() {
        const context = this;
        const args = arguments;
        const later = function() {
            timeout = null;
            if (!immediate) func.apply(context, args);
        };
        const callNow = immediate && !timeout;
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
        if (callNow) func.apply(context, args);
    };
}

// Initialize additional features when page loads
window.addEventListener('load', function() {
    console.log('Page fully loaded');
    setupTouchSupport();
    
    // Force show floating items if they're still not visible
    const floatingItems = document.querySelectorAll('.floating-item');
    floatingItems.forEach(item => {
        item.style.opacity = '1';
        item.style.transform = 'translateY(0)';
    });
});

// Handle window resize
window.addEventListener('resize', debounce(function() {
    console.log('Window resized - recalculating layouts');
}, 250));