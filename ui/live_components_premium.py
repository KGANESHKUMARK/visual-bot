"""
Premium 2026 UI/UX Components - Modern college website with Bento grid
"""

import gradio as gr


def create_college_hero():
    """Create immersive hero section with kinetic typography."""
    return gr.HTML("""
    <div class="hero-section">
        <h1>College Institute of Science & Technology</h1>
        <p>
            Empowering the next generation of innovators through world-class education,
            cutting-edge research, and transformative learning experiences.
        </p>
    </div>
    """)


def create_about_section():
    """Create About section with glassmorphism card."""
    return gr.HTML("""
    <div class="college-section">
        <h2>About College University</h2>
        <p>
            College Institute of Science and Technology stands as one of India's premier universities,
            offering comprehensive programs across Engineering, Management, Medicine, and Sciences.
        </p>
        <p>
            With a legacy spanning over three decades, we've cultivated a vibrant ecosystem of
            innovation, research excellence, and global collaboration. Our 250-acre campus features
            state-of-the-art infrastructure, world-class laboratories, and modern learning facilities.
        </p>
        <p>
            Home to 50,000+ students from across India and 95+ countries, College creates a truly
            multicultural learning environment that prepares students for global careers.
        </p>
    </div>
    """)


def create_programs_section():
    """Create programs section with Bento grid cards."""
    return gr.HTML("""
    <div class="college-section">
        <h2>Academic Programs</h2>
        
        <div class="program-card">
            <h3>🎓 Engineering & Technology</h3>
            <p>
                B.Tech, M.Tech, and Ph.D. programs in Computer Science, AI/ML, Electronics,
                Mechanical, Civil, and emerging technologies with industry-aligned curriculum.
            </p>
        </div>
        
        <div class="program-card">
            <h3>💼 Management Studies</h3>
            <p>
                MBA and specialized management programs focusing on leadership, entrepreneurship,
                digital transformation, and global business practices.
            </p>
        </div>
        
        <div class="program-card">
            <h3>🏥 Medical & Health Sciences</h3>
            <p>
                MBBS, BDS, Nursing, Physiotherapy, and allied health programs with modern
                medical facilities, teaching hospitals, and clinical training centers.
            </p>
        </div>
        
        <div class="program-card">
            <h3>🔬 Science & Humanities</h3>
            <p>
                Undergraduate and postgraduate programs in Physics, Chemistry, Mathematics,
                Biotechnology, and core sciences with advanced research facilities.
            </p>
        </div>
    </div>
    """)


def create_contact_section():
    """Create contact section with modern styling."""
    return gr.HTML("""
    <div class="college-section">
        <h2>Connect With Us</h2>
        
        <p><strong>Main Campus</strong><br>
        College Institute of Science and Technology<br>
        Kattankulathur - 603203<br>
        Chengalpattu District, Tamil Nadu, India</p>
        
        <p><strong>Contact Information</strong><br>
        Phone: +91-44-2741 7000<br>
        Email: info@Collegeist.edu.in<br>
        Website: www.Collegeist.edu.in</p>
        
        <p><strong>Admissions</strong><br>
        Email: admissions@Collegeist.edu.in<br>
        Toll Free: 1800-425-4747</p>
    </div>
    """)


def create_college_footer():
    """Create minimal elegant footer."""
    return gr.HTML("""
    <div class="live-footer">
        <p>
            <strong>College Institute of Science and Technology</strong><br>
            Kattankulathur, Tamil Nadu 603203, India<br>
            Phone: +91-44-2741 7000 | Email: info@Collegeist.edu.in<br><br>
            NAAC A++ Accredited | Ranked Among Top Universities in India<br>
            © 2026 College Institute. All rights reserved.
        </p>
    </div>
    """)
