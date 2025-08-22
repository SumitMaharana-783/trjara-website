const smokes = document.querySelectorAll('.smoke');
let smokeIndex = 0;
let lastSmokeTime = 0;
let lastMousePosition = { x: 0, y: 0 };
const SMOKE_THROTTLE_TIME = 50;
const MAX_SMOKE_THROTTLE_TIME = 150;

// Define selectors for interactive elements
const interactiveSelectors = 'a, button, .btn, input, textarea, select, .nav-link, input[type="submit"], input[type="button"], input[type="radio"], input[type="checkbox"], .clickable, [role="button"], .form-control:focus, .arrow-circle';




// Utility to check if mouse is over an interactive element
function isOverInteractiveElement(x, y) {
    const el = document.elementFromPoint(x, y);
    return el && el.closest(interactiveSelectors);
}

document.addEventListener('mousemove', e => {
    const x = e.clientX;
    const y = e.clientY;

    // Prevent smoke if hovering over interactive elements
    if (isOverInteractiveElement(x, y)) return;

    const currentTime = Date.now();
    const deltaX = x - lastMousePosition.x;
    const deltaY = y - lastMousePosition.y;
    const distance = Math.sqrt(deltaX * deltaX + deltaY * deltaY);

    let throttleTime = SMOKE_THROTTLE_TIME;
    if (distance > 50) {
        throttleTime = MAX_SMOKE_THROTTLE_TIME;
    } else if (distance > 20) {
        throttleTime = SMOKE_THROTTLE_TIME * 1.5;
    }

    if (currentTime - lastSmokeTime > throttleTime) {
        const smoke = smokes[smokeIndex];

        const offsetX = 28;
        const offsetY = 26;

        smoke.style.left = (x + offsetX) + 'px';
        smoke.style.top = (y + offsetY) + 'px';

        const speedFactor = Math.min(distance / 30, 2);
        const randomRotation = (Math.random() * 40 - 20) * (1 + speedFactor * 0.3);
        const randomScale = 1 + (Math.random() * 1.5) * (1 + speedFactor * 0.2);

        smoke.style.animation = 'none';
        smoke.offsetHeight; // force reflow
        smoke.style.transform = `scale(${randomScale}) translate(0, 0) rotate(${randomRotation}deg)`;

        const animationName = smokeIndex % 2 === 0 ? 'smokeAnimation' : 'smokeAnimation2';
        smoke.style.animation = `${animationName} 1s ease-out forwards`;

        smokeIndex = (smokeIndex + 1) % smokes.length;
        lastSmokeTime = currentTime;
    }

    lastMousePosition = { x, y };
});

// Preload the cursor image
const img1 = new Image();
img1.src = '/static/images/cursor/delivery.png';
