// script.js - UI Helper Functions
// Note: Main chat logic is handled inside index.html for Streamlit compatibility

document.addEventListener('DOMContentLoaded', function() {
    console.log('UI Scripts Loaded');
    
    // Auto-resize textarea as user types
    const messageInput = document.getElementById('message-input');
    if (messageInput) {
        messageInput.addEventListener('input', function() {
            this.style.height = 'auto';
            this.style.height = this.scrollHeight + 'px';
        });
    }
    
    // Settings modal toggle (if modal exists in HTML)
    const settingsBtn = document.getElementById('settings-btn');
    const closeSettings = document.getElementById('close-settings');
    const settingsModal = document.getElementById('settings-modal');
    
    if (settingsBtn && settingsModal) {
        settingsBtn.addEventListener('click', () => {
            settingsModal.classList.add('active');
        });
    }
    
    if (closeSettings && settingsModal) {
        closeSettings.addEventListener('click', () => {
            settingsModal.classList.remove('active');
        });
    }
    
    // Theme toggle interaction
    const themeToggle = document.getElementById('theme-toggle');
    if (themeToggle) {
        themeToggle.addEventListener('click', function() {
            const body = document.body;
            if (body.classList.contains('dark-mode')) {
                body.classList.remove('dark-mode');
                body.classList.add('light-mode');
                
                // Update button text/icon if they exist
                const span = this.querySelector('span');
                const icon = this.querySelector('i');
                if (span) span.textContent = 'Light Mode';
                if (icon) icon.className = 'fas fa-sun';
            } else {
                body.classList.remove('light-mode');
                body.classList.add('dark-mode');
                
                if (span) span.textContent = 'Dark Mode';
                if (icon) icon.className = 'fas fa-moon';
            }
        });
    }
});