"""
Vivekanandha Educational Institutions - Premium 2026 UI Components
Real content with modern design
"""

import gradio as gr


def create_hero_section():
    """Hero section with TNEA code and CTAs."""
    return gr.HTML("""
    <div class="hero-section">
        <div class="hero-badge">TNEA Counselling Code: 2620</div>
        <h1>Vivekanandha Educational Institutions & Hospitals</h1>
        <p class="hero-subtitle">Empowering Women Through Education & Innovation</p>
        <p class="hero-description">
            A legacy of excellence in education, healthcare, and research.<br>
            Nurturing future leaders with world-class facilities and expert faculty.
        </p>
        <div class="hero-cta">
            <button class="cta-primary">Apply Now</button>
            <button class="cta-secondary">Explore Courses</button>
        </div>
    </div>
    """)


def create_leadership_section():
    """Leadership team cards."""
    return gr.HTML("""
    <div class="college-section">
        <h2>Leadership Excellence</h2>
        <p style="text-align: center; margin-bottom: 40px;">
            Guided by visionary leaders committed to educational excellence
        </p>
        
        <div class="leadership-grid">
            <div class="leader-card">
                <div class="leader-icon">👨‍💼</div>
                <h3>Prof. Dr. M. Karunanithi</h3>
                <p class="leader-title">Chairman & Secretary</p>
                <p class="leader-desc">
                    Visionary leader driving educational innovation and institutional growth
                </p>
                <button class="leader-btn">Read More →</button>
            </div>
            
            <div class="leader-card">
                <div class="leader-icon">👔</div>
                <h3>Prof. S. Kuppuswami</h3>
                <p class="leader-title">Executive Director</p>
                <p class="leader-desc">
                    Strategic leadership in academic excellence and infrastructure development
                </p>
                <button class="leader-btn">Read More →</button>
            </div>
            
            <div class="leader-card">
                <div class="leader-icon">🎓</div>
                <h3>Dr. KCK. Vijayakumar</h3>
                <p class="leader-title">Principal</p>
                <p class="leader-desc">
                    Academic leadership fostering research and student development
                </p>
                <button class="leader-btn">Read More →</button>
            </div>
        </div>
    </div>
    """)


def create_rankings_section():
    """News and rankings scrolling section."""
    return gr.HTML("""
    <div class="college-section rankings-section">
        <h2>Rankings & Recognition</h2>
        <p style="text-align: center; margin-bottom: 40px;">
            Consistently ranked among India's top educational institutions
        </p>
        
        <div class="rankings-scroll">
            <div class="ranking-card">
                <div class="ranking-badge">🏆</div>
                <h4>The WEEK Ranking</h4>
                <p>Best Private Engineering Institutions 2025</p>
            </div>
            
            <div class="ranking-card">
                <div class="ranking-badge">⭐</div>
                <h4>India Today Ranking</h4>
                <p>Top Engineering Colleges 2025</p>
            </div>
            
            <div class="ranking-card">
                <div class="ranking-badge">🔬</div>
                <h4>Anna University</h4>
                <p>Recognized as Research Institute</p>
            </div>
            
            <div class="ranking-card">
                <div class="ranking-badge">📊</div>
                <h4>Careers360 AA+</h4>
                <p>Excellence in Engineering Education</p>
            </div>
            
            <div class="ranking-card">
                <div class="ranking-badge">🎖️</div>
                <h4>Excellence Award</h4>
                <p>Engineering Education Excellence 2025</p>
            </div>
        </div>
    </div>
    """)


def create_institutions_section():
    """Institutions bento grid."""
    return gr.HTML("""
    <div class="college-section">
        <h2>Our Institutions</h2>
        <p style="text-align: center; margin-bottom: 40px;">
            Comprehensive education across multiple disciplines
        </p>
        
        <div class="institutions-grid">
            <div class="institution-card featured">
                <div class="inst-icon">🎓</div>
                <h3>College of Engineering for Women</h3>
                <p>Premier engineering education with cutting-edge labs</p>
            </div>
            
            <div class="institution-card">
                <div class="inst-icon">🏥</div>
                <h3>Medical College & Hospital</h3>
                <p>Advanced healthcare education and services</p>
            </div>
            
            <div class="institution-card">
                <div class="inst-icon">🦷</div>
                <h3>Dental College</h3>
                <p>Comprehensive dental education and care</p>
            </div>
            
            <div class="institution-card">
                <div class="inst-icon">👩‍⚕️</div>
                <h3>Nursing Colleges</h3>
                <p>Professional nursing education programs</p>
            </div>
            
            <div class="institution-card">
                <div class="inst-icon">💊</div>
                <h3>Pharmacy Colleges</h3>
                <p>Pharmaceutical sciences and research</p>
            </div>
            
            <div class="institution-card">
                <div class="inst-icon">🔬</div>
                <h3>Arts & Science Colleges</h3>
                <p>Diverse academic programs in sciences and humanities</p>
            </div>
            
            <div class="institution-card">
                <div class="inst-icon">📚</div>
                <h3>Education Colleges</h3>
                <p>Teacher training and educational leadership</p>
            </div>
            
            <div class="institution-card">
                <div class="inst-icon">🩺</div>
                <h3>Allied Health Sciences</h3>
                <p>Specialized healthcare professional programs</p>
            </div>
        </div>
    </div>
    """)


def create_events_section():
    """Events and scholarship section."""
    return gr.HTML("""
    <div class="college-section event-section">
        <div class="event-highlight">
            <div class="event-icon">🎯</div>
            <h2>Vivekanandha Merit Scholarship Entrance Exam 2026</h2>
            <p>Unlock your potential with our merit-based scholarship program</p>
            <div class="event-actions">
                <button class="cta-primary">Register Now</button>
                <div class="countdown">
                    <span class="countdown-item"><strong>45</strong> Days</span>
                    <span class="countdown-item"><strong>12</strong> Hours</span>
                    <span class="countdown-item"><strong>30</strong> Minutes</span>
                </div>
            </div>
        </div>
    </div>
    """)


def create_links_section():
    """Important links grid."""
    return gr.HTML("""
    <div class="college-section">
        <h2>Quick Access</h2>
        <div class="links-grid">
            <a href="#" class="link-card">
                <div class="link-icon">📝</div>
                <h4>Admission</h4>
            </a>
            <a href="#" class="link-card">
                <div class="link-icon">🏢</div>
                <h4>Departments</h4>
            </a>
            <a href="#" class="link-card">
                <div class="link-icon">🔬</div>
                <h4>Research</h4>
            </a>
            <a href="#" class="link-card">
                <div class="link-icon">🤝</div>
                <h4>MoU</h4>
            </a>
            <a href="#" class="link-card">
                <div class="link-icon">📸</div>
                <h4>Gallery</h4>
            </a>
            <a href="#" class="link-card">
                <div class="link-icon">⭐</div>
                <h4>NAAC / NIRF</h4>
            </a>
            <a href="#" class="link-card">
                <div class="link-icon">📋</div>
                <h4>Grievance Portal</h4>
            </a>
            <a href="#" class="link-card">
                <div class="link-icon">📄</div>
                <h4>Policies</h4>
            </a>
        </div>
    </div>
    """)


def create_digital_services():
    """Digital services dashboard."""
    return gr.HTML("""
    <div class="college-section">
        <h2>Digital Services</h2>
        <div class="services-grid">
            <div class="service-card">
                <div class="service-icon">💳</div>
                <h3>Fee Payment</h3>
                <p>Secure online payment portal</p>
                <button class="service-btn">Pay Now →</button>
            </div>
            
            <div class="service-card">
                <div class="service-icon">👨‍🎓</div>
                <h3>Student Login</h3>
                <p>Access your student dashboard</p>
                <button class="service-btn">Login →</button>
            </div>
            
            <div class="service-card">
                <div class="service-icon">👨‍🏫</div>
                <h3>Faculty Login</h3>
                <p>Faculty portal and resources</p>
                <button class="service-btn">Login →</button>
            </div>
        </div>
    </div>
    """)


def create_contact_section():
    """Contact information section."""
    return gr.HTML("""
    <div class="college-section contact-section">
        <h2>Connect With Us</h2>
        
        <div class="contact-grid">
            <div class="contact-card">
                <h3>📍 Main Campus</h3>
                <p>
                    Vivekanandha College of Engineering for Women<br>
                    Elayampalayam, Tiruchengode<br>
                    Namakkal - 637205<br>
                    Tamil Nadu, India
                </p>
            </div>
            
            <div class="contact-card">
                <h3>📞 Contact</h3>
                <p>
                    <strong>Phone:</strong> +91 94437 34562<br>
                    <strong>Email:</strong> principal@vcew.ac.in<br>
                    <strong>Website:</strong> www.vcew.ac.in
                </p>
            </div>
            
            <div class="contact-card">
                <h3>🎓 Admissions</h3>
                <p>
                    <strong>Tiruchengode Campus</strong><br>
                    Admission Helpline<br><br>
                    <strong>Sankagiri Campus</strong><br>
                    Admission Office
                </p>
            </div>
        </div>
        
        <div class="contact-actions">
            <button class="cta-primary">📞 Call Now</button>
            <button class="cta-secondary">📧 Email Us</button>
            <button class="cta-secondary">🗺️ View Map</button>
        </div>
    </div>
    """)


def create_footer():
    """Premium footer."""
    return gr.HTML("""
    <div class="live-footer">
        <div class="footer-content">
            <div class="footer-section">
                <h4>Vivekanandha Educational Institutions</h4>
                <p>Empowering women through education since decades</p>
            </div>
            <div class="footer-section">
                <h4>Quick Links</h4>
                <p>Admission | Courses | Research | Contact</p>
            </div>
            <div class="footer-section">
                <h4>Follow Us</h4>
                <p>Facebook | Twitter | LinkedIn | Instagram</p>
            </div>
        </div>
        <div class="footer-bottom">
            <p>
                <strong>TNEA Code: 2620</strong> | NAAC A++ Accredited<br>
                © 2026 Vivekanandha Educational Institutions. All rights reserved.
            </p>
        </div>
    </div>
    """)
