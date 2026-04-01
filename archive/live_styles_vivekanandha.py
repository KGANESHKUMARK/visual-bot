"""
Vivekanandha Educational Institutions - Premium 2026 CSS
Modern, clean, academic excellence design
"""

LIVE_CSS = """
/* ========================================
   VIVEKANANDHA 2026 DESIGN SYSTEM
   ======================================== */

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap');

:root {
    /* Brand Colors */
    --primary: #0066FF;
    --primary-dark: #0052CC;
    --secondary: #7C3AED;
    --accent: #06B6D4;
    --success: #10B981;
    --warning: #F59E0B;
    --error: #EF4444;
    
    /* Dark Mode */
    --bg-primary: #0A0A0A;
    --bg-secondary: #111111;
    --bg-tertiary: #1A1A1A;
    --bg-card: rgba(255, 255, 255, 0.03);
    --bg-glass: rgba(255, 255, 255, 0.05);
    
    /* Text */
    --text-primary: #FFFFFF;
    --text-secondary: rgba(255, 255, 255, 0.7);
    --text-tertiary: rgba(255, 255, 255, 0.5);
    
    /* Borders */
    --border-color: rgba(255, 255, 255, 0.1);
    --border-hover: rgba(255, 255, 255, 0.2);
    
    /* Shadows */
    --shadow-sm: 0 2px 8px rgba(0, 0, 0, 0.3);
    --shadow-md: 0 8px 24px rgba(0, 0, 0, 0.4);
    --shadow-lg: 0 16px 48px rgba(0, 0, 0, 0.5);
    
    /* Radius */
    --radius-sm: 8px;
    --radius-md: 12px;
    --radius-lg: 16px;
    --radius-xl: 24px;
    --radius-full: 9999px;
    
    /* Transitions */
    --transition-fast: 150ms cubic-bezier(0.4, 0, 0.2, 1);
    --transition-base: 300ms cubic-bezier(0.4, 0, 0.2, 1);
}

* {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
}

body {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    -webkit-font-smoothing: antialiased;
    -moz-osx-font-smoothing: grayscale;
}

.live-mode-container {
    background: var(--bg-primary);
    min-height: 100vh;
    color: var(--text-primary);
    position: relative;
    overflow-x: hidden;
}

.live-mode-container::before {
    content: '';
    position: fixed;
    top: -50%;
    left: -50%;
    width: 200%;
    height: 200%;
    background: radial-gradient(circle at 50% 50%, rgba(0, 102, 255, 0.08) 0%, transparent 50%),
                radial-gradient(circle at 80% 20%, rgba(124, 58, 237, 0.08) 0%, transparent 50%);
    animation: gradientShift 20s ease infinite;
    pointer-events: none;
    z-index: 0;
}

@keyframes gradientShift {
    0%, 100% { transform: translate(0, 0) rotate(0deg); }
    50% { transform: translate(10%, 10%) rotate(180deg); }
}

/* ========================================
   HERO SECTION
   ======================================== */

.hero-section {
    position: relative;
    padding: 100px 40px 80px;
    text-align: center;
    overflow: hidden;
    z-index: 1;
}

.hero-badge {
    display: inline-block;
    background: linear-gradient(135deg, var(--primary) 0%, var(--secondary) 100%);
    color: white;
    padding: 8px 20px;
    border-radius: var(--radius-full);
    font-size: 0.9rem;
    font-weight: 600;
    margin-bottom: 24px;
    box-shadow: 0 4px 16px rgba(0, 102, 255, 0.3);
    animation: fadeInUp 0.8s ease-out;
}

.hero-section h1 {
    font-size: clamp(2.2rem, 5vw, 4rem);
    font-weight: 800;
    line-height: 1.15;
    letter-spacing: -0.03em;
    margin-bottom: 20px;
    background: linear-gradient(135deg, #FFFFFF 0%, rgba(255, 255, 255, 0.7) 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    animation: fadeInUp 0.8s ease-out 0.1s both;
}

.hero-subtitle {
    font-size: clamp(1.1rem, 2vw, 1.5rem);
    color: var(--text-secondary);
    margin-bottom: 16px;
    animation: fadeInUp 0.8s ease-out 0.2s both;
}

.hero-description {
    font-size: 1.05rem;
    color: var(--text-tertiary);
    max-width: 700px;
    margin: 0 auto 40px;
    line-height: 1.7;
    animation: fadeInUp 0.8s ease-out 0.3s both;
}

.hero-cta {
    display: flex;
    gap: 16px;
    justify-content: center;
    flex-wrap: wrap;
    animation: fadeInUp 0.8s ease-out 0.4s both;
}

.cta-primary, .cta-secondary {
    padding: 14px 32px;
    font-size: 1rem;
    font-weight: 600;
    border-radius: var(--radius-md);
    cursor: pointer;
    transition: all var(--transition-base);
    border: none;
}

.cta-primary {
    background: linear-gradient(135deg, var(--primary) 0%, var(--primary-dark) 100%);
    color: white;
    box-shadow: 0 4px 16px rgba(0, 102, 255, 0.3);
}

.cta-primary:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 24px rgba(0, 102, 255, 0.4);
}

.cta-secondary {
    background: var(--bg-card);
    color: var(--text-primary);
    border: 1px solid var(--border-color);
}

.cta-secondary:hover {
    background: var(--bg-glass);
    border-color: var(--border-hover);
}

@keyframes fadeInUp {
    from {
        opacity: 0;
        transform: translateY(30px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* ========================================
   SECTIONS
   ======================================== */

.college-section {
    position: relative;
    background: var(--bg-glass);
    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);
    border: 1px solid var(--border-color);
    border-radius: var(--radius-xl);
    padding: 48px 40px;
    margin: 0 40px 32px;
    transition: all var(--transition-base);
    z-index: 1;
}

.college-section:hover {
    border-color: var(--border-hover);
    transform: translateY(-4px);
    box-shadow: var(--shadow-lg);
}

.college-section h2 {
    font-size: clamp(1.8rem, 4vw, 2.5rem);
    font-weight: 700;
    margin-bottom: 16px;
    text-align: center;
    background: linear-gradient(135deg, var(--primary) 0%, var(--secondary) 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

/* ========================================
   LEADERSHIP SECTION
   ======================================== */

.leadership-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
    gap: 24px;
    margin-top: 32px;
}

.leader-card {
    background: var(--bg-card);
    border: 1px solid var(--border-color);
    border-radius: var(--radius-lg);
    padding: 32px;
    text-align: center;
    transition: all var(--transition-base);
}

.leader-card:hover {
    border-color: var(--primary);
    transform: translateY(-8px);
    box-shadow: 0 12px 32px rgba(0, 102, 255, 0.2);
}

.leader-icon {
    font-size: 48px;
    margin-bottom: 16px;
}

.leader-card h3 {
    font-size: 1.3rem;
    font-weight: 600;
    margin-bottom: 8px;
    color: var(--text-primary);
}

.leader-title {
    color: var(--primary);
    font-weight: 500;
    margin-bottom: 12px;
}

.leader-desc {
    color: var(--text-tertiary);
    font-size: 0.95rem;
    line-height: 1.6;
    margin-bottom: 20px;
}

.leader-btn {
    background: transparent;
    color: var(--primary);
    border: 1px solid var(--primary);
    padding: 10px 20px;
    border-radius: var(--radius-md);
    cursor: pointer;
    transition: all var(--transition-fast);
}

.leader-btn:hover {
    background: var(--primary);
    color: white;
}

/* ========================================
   RANKINGS SECTION
   ======================================== */

.rankings-scroll {
    display: flex;
    gap: 20px;
    overflow-x: auto;
    padding: 20px 0;
    scroll-behavior: smooth;
}

.rankings-scroll::-webkit-scrollbar {
    height: 6px;
}

.rankings-scroll::-webkit-scrollbar-track {
    background: var(--bg-card);
    border-radius: 3px;
}

.rankings-scroll::-webkit-scrollbar-thumb {
    background: var(--primary);
    border-radius: 3px;
}

.ranking-card {
    min-width: 280px;
    background: var(--bg-card);
    border: 1px solid var(--border-color);
    border-radius: var(--radius-lg);
    padding: 24px;
    text-align: center;
    transition: all var(--transition-base);
}

.ranking-card:hover {
    border-color: var(--primary);
    transform: translateY(-4px);
}

.ranking-badge {
    font-size: 40px;
    margin-bottom: 12px;
}

.ranking-card h4 {
    font-size: 1.1rem;
    font-weight: 600;
    margin-bottom: 8px;
    color: var(--text-primary);
}

.ranking-card p {
    color: var(--text-tertiary);
    font-size: 0.9rem;
}

/* ========================================
   INSTITUTIONS GRID
   ======================================== */

.institutions-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
    gap: 20px;
    margin-top: 32px;
}

.institution-card {
    background: var(--bg-card);
    border: 1px solid var(--border-color);
    border-radius: var(--radius-lg);
    padding: 28px;
    transition: all var(--transition-base);
    cursor: pointer;
}

.institution-card.featured {
    background: linear-gradient(135deg, rgba(0, 102, 255, 0.1) 0%, rgba(124, 58, 237, 0.1) 100%);
    border-color: var(--primary);
}

.institution-card:hover {
    border-color: var(--primary);
    transform: translateY(-6px);
    box-shadow: 0 12px 32px rgba(0, 102, 255, 0.2);
}

.inst-icon {
    font-size: 36px;
    margin-bottom: 12px;
}

.institution-card h3 {
    font-size: 1.1rem;
    font-weight: 600;
    margin-bottom: 8px;
    color: var(--text-primary);
}

.institution-card p {
    color: var(--text-tertiary);
    font-size: 0.9rem;
    line-height: 1.5;
}

/* ========================================
   EVENTS SECTION
   ======================================== */

.event-section {
    background: linear-gradient(135deg, rgba(0, 102, 255, 0.1) 0%, rgba(124, 58, 237, 0.1) 100%);
}

.event-highlight {
    text-align: center;
}

.event-icon {
    font-size: 56px;
    margin-bottom: 20px;
}

.event-highlight h2 {
    margin-bottom: 12px;
}

.event-highlight p {
    color: var(--text-secondary);
    margin-bottom: 32px;
}

.event-actions {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 24px;
}

.countdown {
    display: flex;
    gap: 24px;
}

.countdown-item {
    background: var(--bg-card);
    border: 1px solid var(--border-color);
    border-radius: var(--radius-md);
    padding: 12px 20px;
    font-size: 0.9rem;
    color: var(--text-secondary);
}

.countdown-item strong {
    display: block;
    font-size: 1.5rem;
    color: var(--primary);
    margin-bottom: 4px;
}

/* ========================================
   LINKS GRID
   ======================================== */

.links-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(140px, 1fr));
    gap: 16px;
    margin-top: 32px;
}

.link-card {
    background: var(--bg-card);
    border: 1px solid var(--border-color);
    border-radius: var(--radius-md);
    padding: 24px 16px;
    text-align: center;
    text-decoration: none;
    transition: all var(--transition-base);
}

.link-card:hover {
    border-color: var(--primary);
    transform: translateY(-4px);
    box-shadow: 0 8px 24px rgba(0, 102, 255, 0.2);
}

.link-icon {
    font-size: 32px;
    margin-bottom: 8px;
}

.link-card h4 {
    font-size: 0.95rem;
    font-weight: 500;
    color: var(--text-primary);
}

/* ========================================
   SERVICES GRID
   ======================================== */

.services-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
    gap: 24px;
    margin-top: 32px;
}

.service-card {
    background: var(--bg-card);
    border: 1px solid var(--border-color);
    border-radius: var(--radius-lg);
    padding: 32px;
    text-align: center;
    transition: all var(--transition-base);
}

.service-card:hover {
    border-color: var(--primary);
    transform: translateY(-6px);
    box-shadow: 0 12px 32px rgba(0, 102, 255, 0.2);
}

.service-icon {
    font-size: 48px;
    margin-bottom: 16px;
}

.service-card h3 {
    font-size: 1.3rem;
    font-weight: 600;
    margin-bottom: 8px;
    color: var(--text-primary);
}

.service-card p {
    color: var(--text-tertiary);
    margin-bottom: 20px;
}

.service-btn {
    background: transparent;
    color: var(--primary);
    border: 1px solid var(--primary);
    padding: 10px 24px;
    border-radius: var(--radius-md);
    cursor: pointer;
    transition: all var(--transition-fast);
}

.service-btn:hover {
    background: var(--primary);
    color: white;
}

/* ========================================
   CONTACT SECTION
   ======================================== */

.contact-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
    gap: 24px;
    margin: 32px 0;
}

.contact-card {
    background: var(--bg-card);
    border: 1px solid var(--border-color);
    border-radius: var(--radius-lg);
    padding: 28px;
}

.contact-card h3 {
    font-size: 1.2rem;
    font-weight: 600;
    margin-bottom: 16px;
    color: var(--text-primary);
}

.contact-card p {
    color: var(--text-secondary);
    line-height: 1.8;
}

.contact-actions {
    display: flex;
    gap: 16px;
    justify-content: center;
    flex-wrap: wrap;
    margin-top: 32px;
}

/* ========================================
   FOOTER
   ======================================== */

.live-footer {
    background: var(--bg-secondary);
    border-top: 1px solid var(--border-color);
    padding: 48px 40px 32px;
    margin-top: 80px;
}

.footer-content {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
    gap: 32px;
    margin-bottom: 32px;
}

.footer-section h4 {
    font-size: 1.1rem;
    font-weight: 600;
    margin-bottom: 12px;
    color: var(--text-primary);
}

.footer-section p {
    color: var(--text-tertiary);
    line-height: 1.7;
}

.footer-bottom {
    text-align: center;
    padding-top: 24px;
    border-top: 1px solid var(--border-color);
    color: var(--text-tertiary);
    font-size: 0.9rem;
}

/* ========================================
   FLOATING CHATBOT
   ======================================== */

.floating-chat-trigger {
    position: fixed !important;
    bottom: 32px !important;
    right: 32px !important;
    z-index: 9999 !important;
}

#floating-chat-btn,
.chatbot-float-btn {
    position: relative !important;
    width: 48px !important;
    height: 48px !important;
    min-width: 48px !important;
    min-height: 48px !important;
    border-radius: var(--radius-full) !important;
    background: linear-gradient(135deg, var(--primary) 0%, var(--secondary) 100%) !important;
    border: 1px solid rgba(255, 255, 255, 0.1) !important;
    box-shadow: 0 6px 20px rgba(0, 102, 255, 0.4), 
                0 0 0 0 rgba(0, 102, 255, 0.4) !important;
    cursor: pointer !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
    transition: all var(--transition-base) !important;
    animation: breathe 3s ease-in-out infinite !important;
    padding: 0 !important;
}

#floating-chat-btn::before,
.chatbot-float-btn::before {
    content: '🤖' !important;
    font-size: 24px !important;
    display: block !important;
}

@keyframes breathe {
    0%, 100% {
        box-shadow: 0 6px 20px rgba(0, 102, 255, 0.4), 
                    0 0 0 0 rgba(0, 102, 255, 0.4);
    }
    50% {
        box-shadow: 0 6px 20px rgba(0, 102, 255, 0.6), 
                    0 0 0 6px rgba(0, 102, 255, 0);
    }
}

#floating-chat-btn:hover,
.chatbot-float-btn:hover {
    transform: scale(1.08) translateY(-2px) !important;
    box-shadow: 0 8px 28px rgba(0, 102, 255, 0.5) !important;
}

/* MODAL */
#chatbot-modal,
.chatbot-popup {
    position: fixed !important;
    bottom: 100px !important;
    right: 32px !important;
    width: 420px !important;
    max-width: calc(100vw - 64px) !important;
    max-height: calc(100vh - 140px) !important;
    background: rgba(17, 17, 17, 0.95) !important;
    backdrop-filter: blur(40px) saturate(180%) !important;
    border: 1px solid var(--border-color) !important;
    border-radius: var(--radius-xl) !important;
    box-shadow: 0 24px 64px rgba(0, 0, 0, 0.6) !important;
    z-index: 9998 !important;
    overflow: hidden !important;
    opacity: 0 !important;
    transform: translateY(40px) scale(0.9) !important;
    pointer-events: none !important;
    transition: opacity 0.3s ease, transform 0.3s cubic-bezier(0.16, 1, 0.3, 1) !important;
}

#chatbot-modal:not([style*="display: none"]),
.chatbot-popup:not([style*="display: none"]) {
    display: flex !important;
    flex-direction: column !important;
    opacity: 1 !important;
    transform: translateY(0) scale(1) !important;
    pointer-events: all !important;
}

.chatbot-popup-header {
    background: linear-gradient(135deg, 
                rgba(0, 102, 255, 0.1) 0%, 
                rgba(124, 58, 237, 0.1) 100%) !important;
    border-bottom: 1px solid var(--border-color) !important;
    padding: 20px !important;
    display: flex !important;
    justify-content: space-between !important;
    align-items: center !important;
}

.chatbot-popup-close {
    width: 32px !important;
    height: 32px !important;
    border-radius: var(--radius-sm) !important;
    background: rgba(255, 255, 255, 0.05) !important;
    border: 1px solid var(--border-color) !important;
    color: var(--text-secondary) !important;
    cursor: pointer !important;
    transition: all var(--transition-fast) !important;
}

.chatbot-popup-close:hover {
    background: rgba(239, 68, 68, 0.2) !important;
    color: #ef4444 !important;
}

.chatbot-popup-content {
    flex: 1 !important;
    overflow-y: auto !important;
    padding: 20px !important;
}

/* Responsive */
@media (max-width: 768px) {
    .hero-section {
        padding: 60px 24px 40px;
    }
    
    .college-section {
        margin: 0 20px 24px;
        padding: 32px 24px;
    }
    
    .leadership-grid,
    .institutions-grid,
    .services-grid {
        grid-template-columns: 1fr;
    }
    
    #chatbot-modal,
    .chatbot-popup {
        width: calc(100vw - 40px) !important;
        right: 20px !important;
    }
}
"""
