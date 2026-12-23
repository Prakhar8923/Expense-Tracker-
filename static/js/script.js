// ============================================================
// Ledger — Personal Expense Tracker Interactive Scripts
// ============================================================

document.addEventListener('DOMContentLoaded', () => {
    // 1. Theme Toggle (Light / Dark)
    const themeToggle = document.getElementById('themeToggle');
    const toggleTheme = () => {
        const current = document.documentElement.getAttribute('data-theme');
        const next = current === 'dark' ? 'light' : 'dark';
        if (next === 'dark') {
            document.documentElement.setAttribute('data-theme', 'dark');
        } else {
            document.documentElement.removeAttribute('data-theme');
        }
        localStorage.setItem('ledger-theme', next);
        window.dispatchEvent(new CustomEvent('ledger:themechange', { detail: { theme: next } }));
    };

    if (themeToggle) {
        themeToggle.addEventListener('click', toggleTheme);
    }

    // Keyboard shortcut 'T' to toggle theme when not typing
    document.addEventListener('keydown', (e) => {
        if (
            (e.key === 't' || e.key === 'T') &&
            !e.metaKey && !e.ctrlKey && !e.altKey &&
            !['INPUT', 'TEXTAREA', 'SELECT'].includes(document.activeElement.tagName)
        ) {
            toggleTheme();
        }
    });

    // 2. Auto-dismiss toast notifications after 4 seconds
    const flashMessages = document.querySelectorAll('.flash-message');
    flashMessages.forEach((message) => {
        setTimeout(() => {
            message.style.transition = 'opacity 0.25s ease, transform 0.25s ease';
            message.style.opacity = '0';
            message.style.transform = 'translateY(8px)';
            setTimeout(() => message.remove(), 260);
        }, 4000);
    });
});
