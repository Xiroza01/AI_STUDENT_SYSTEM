// Main Script File
document.addEventListener('DOMContentLoaded', function() {
    // Basic navigation active state setter based on URL path
    const currentLocation = location.pathname;
    const navItems = document.querySelectorAll('.nav-item');
    
    navItems.forEach(item => {
        if(currentLocation.includes(item.getAttribute('href'))) {
            item.classList.add('active');
        }
    });
    
    // Auto-hide flash messages after 5 seconds
    const flashMessages = document.querySelectorAll('.flash-message');
    if (flashMessages.length > 0) {
        setTimeout(() => {
            flashMessages.forEach(msg => {
                msg.style.opacity = '0';
                msg.style.transform = 'translateY(-10px)';
                msg.style.transition = 'all 0.4s ease';
                setTimeout(() => msg.remove(), 400);
            });
        }, 5000);
    }
});
