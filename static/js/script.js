// ============================================================
// Personal Expense Tracker - JavaScript
// ============================================================
// This file contains simple JavaScript functions for the app.
// - Auto-dismiss flash messages
// - Confirm before delete
// ============================================================

// Auto-dismiss flash messages after 4 seconds
document.addEventListener('DOMContentLoaded', function() {
    const flashMessages = document.querySelectorAll('.flash-message');
    
    flashMessages.forEach(function(message) {
        setTimeout(function() {
            message.style.animation = 'slideUp 0.3s ease forwards';
            setTimeout(function() {
                message.remove();
            }, 300);
        }, 4000);
    });
});

// Add slide up animation for dismissing messages
const style = document.createElement('style');
style.textContent = `
    @keyframes slideUp {
        from { transform: translateY(0); opacity: 1; }
        to { transform: translateY(-10px); opacity: 0; }
    }
`;
document.head.appendChild(style);
