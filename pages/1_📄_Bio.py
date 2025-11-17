import streamlit as st

# Page config
st.set_page_config(
    page_title="Bio - Martin Jimenez",
    page_icon="📄",
    layout="wide"
)

# Custom CSS with dynamic styling
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap');
    
    * {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    
    .bio-header {
        font-size: 3rem;
        font-weight: 800;
        background: linear-gradient(135deg, #2563eb 0%, #7c3aed 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 1.5rem;
        letter-spacing: -0.02em;
        animation: fadeInUp 0.8s ease-out;
    }
    
    .section-title {
        font-size: 2rem;
        font-weight: 700;
        color: #1e40af;
        margin-top: 3rem;
        margin-bottom: 1.5rem;
        border-bottom: 3px solid #3b82f6;
        padding-bottom: 0.75rem;
        position: relative;
    }
    
    .section-title:after {
        content: '';
        position: absolute;
        bottom: -3px;
        left: 0;
        width: 60px;
        height: 3px;
        background: linear-gradient(90deg, #2563eb, #7c3aed);
    }
    
    .highlight-box {
        background: linear-gradient(135deg, #e0f2fe 0%, #f0f9ff 100%);
        border-left: 4px solid #2563eb;
        padding: 1.5rem;
        margin: 1rem 0;
        border-radius: 12px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.07);
        transition: transform 0.2s ease;
    }
    
    .highlight-box:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 12px rgba(0,0,0,0.1);
    }
    
    /* Force all markdown text to be white/light for readability on dark background */
    [data-testid="stMarkdownContainer"] ul,
    [data-testid="stMarkdownContainer"] li,
    [data-testid="stMarkdownContainer"] p,
    [data-testid="stMarkdownContainer"] ol,
    [data-testid="stMarkdownContainer"] span {
        color: #ffffff !important;
    }
    
    /* But inside colored boxes, use dark text for contrast */
    .highlight-box,
    .highlight-box * {
        color: #1f2937 !important;
    }
    
    .highlight-box strong {
        color: #1e40af !important;
        font-weight: 700 !important;
    }
    
    /* Keep section headers blue */
    [data-testid="stMarkdownContainer"] h3,
    [data-testid="stMarkdownContainer"] h4 {
        color: #60a5fa !important;
    }
    
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    .profile-image {
        border-radius: 12px;
        box-shadow: 0 8px 16px rgba(0,0,0,0.1);
        transition: transform 0.3s ease;
    }
    
    .profile-image:hover {
        transform: scale(1.05);
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown('<div class="bio-header">Professional Bio</div>', unsafe_allow_html=True)
st.markdown("---")

# Profile section
col1, col2 = st.columns([1, 3])

with col1:
    try:
        st.image("assets/profile.jpg", use_container_width=True)
    except:
        st.info("Add your profile image to assets/profile.jpg")
    st.markdown("<p style='text-align: center; font-weight: 600; color: #1e40af; margin-top: 0.5rem;'>Martin Jimenez</p>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: #64748b; font-size: 0.9rem;'>CS Senior | MSU Denver</p>", unsafe_allow_html=True)

with col2:
    st.markdown("### About Me")
    st.markdown("""
    My name is **Martin Jimenez**, and I am a senior at Metropolitan State University of Denver 
    studying computer science. I have been a professional barber for the last four years until 
    I decided to return to school and finish my degree. After graduation, I am pursuing a career 
    in **product management** because it can incorporate both software development and human interaction, 
    which is ultimately what I want to do.
    
    I bring a unique perspective that combines technical skills with four years of entrepreneurial 
    experience building relationships and managing operations independently. This blend of technical 
    expertise and people-focused work shapes how I approach data analysis and product development.
    """)

st.markdown("---")

# Professional Experience
st.markdown('<div class="section-title">Professional Highlights</div>', unsafe_allow_html=True)

highlights = [
    {
        "title": "BREADCRUMBS | Product Designer & Front-End Lead",
        "location": "Denver, CO | August 2025 - Present",
        "points": [
            "Led the front-end design and development of a prototype web app with a team of 5 engineers, integrating interactive map visualizations through React and open-source mapping libraries",
            "Led sprint planning and testing for 5+ feature releases using Git/GitHub",
            "Presented prototype demo to 20+ faculty and peers, receiving positive feedback for design clarity and user experience"
        ]
    },
    {
        "title": "Marty's Shop | Owner / Professional Barber",
        "location": "Fort Lupton, CO | January 2020 - Present",
        "points": [
            "Served over 300+ returning clients while maintaining a 4.9/5-star average rating",
            "Built and managed a client base of 50+ monthly regulars, increasing retention by 30% through personalized communication",
            "Oversaw 100+ appointments per month while managing financial and scheduling operations independently"
        ]
    },
    {
        "title": "Society of Hispanic Professional Engineers (SHPE) | Founding President",
        "location": "Denver, CO | January 2024 - Present",
        "points": [
            "Founded and established the first SHPE student chapter at MSU Denver, building a leadership board of 6 officers to launch programming and member recruitment",
            "Developed the chapter's long-term growth strategy with a goal to increase membership by 200% by May 2026",
            "Lead chapter meetings, document action items, and oversee execution of ongoing projects"
        ]
    }
]

for highlight in highlights:
    with st.expander(f"**{highlight['title']}**", expanded=True):
        st.caption(highlight['location'])
        for point in highlight['points']:
            st.markdown(f"• {point}")

st.markdown("---")

# Technical Skills
st.markdown('<div class="section-title">Technical Skills</div>', unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("**Programming Languages**")
    skills = ["Java", "JavaScript", "Python", "SQL"]
    for skill in skills:
        st.markdown(f"✓ {skill}")

with col2:
    st.markdown("**Frameworks & Tools**")
    tools = ["React", "Node.js", "Vite", "Git/GitHub"]
    for tool in tools:
        st.markdown(f"✓ {tool}")

with col3:
    st.markdown("**Data & Analytics**")
    analytics = ["Pandas", "NumPy", "Matplotlib", "Streamlit"]
    for item in analytics:
        st.markdown(f"✓ {item}")

st.markdown("---")

# Additional skills
col1, col2 = st.columns(2)

with col1:
    st.markdown("**Professional Skills**")
    prof_skills = ["Public speaking", "Presentation skills", "Product management"]
    for skill in prof_skills:
        st.markdown(f"✓ {skill}")

with col2:
    st.markdown("**Languages**")
    st.markdown("✓ English (Native)")
    st.markdown("✓ Spanish (Bilingual)")

st.markdown("---")

# Visualization Philosophy
st.markdown('<div class="section-title">Visualization Philosophy</div>', unsafe_allow_html=True)

st.markdown("""
<div class="highlight-box">
<strong>Answering Important Questions to Improve My Community</strong>
<br><br>
I believe that data visualization is a powerful tool for community improvement and social impact. 
If we can visualize patterns and find solutions, then we can create changes to achieve new goals. 
My approach to data work is guided by three core principles:
</div>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("#### Clarity")
    st.markdown("""
    Visualizations should be immediately understandable. 
    I prioritize clean design, clear labels, and 
    straightforward chart types that communicate insights 
    without requiring extensive explanation.
    """)

with col2:
    st.markdown("#### Accessibility")
    st.markdown("""
    Data insights should be available to everyone. 
    I use color-blind-safe palettes, provide alt-text, 
    ensure sufficient contrast, and include plain-language 
    explanations for all visualizations.
    """)

with col3:
    st.markdown("#### Ethics")
    st.markdown("""
    When working with data about people, I recognize the 
    responsibility to represent information fairly, 
    acknowledge limitations and biases, and avoid 
    misleading representations.
    """)

st.markdown("---")

# Education
st.markdown('<div class="section-title">🎓 Education</div>', unsafe_allow_html=True)

st.markdown("""
**Bachelor of Science in Computer Science** *(Expected Graduation: 2026)*  
Metropolitan State University of Denver  
Denver, Colorado
""")

st.markdown("---")

# Contact information
st.markdown('<div class="section-title">📫 Connect</div>', unsafe_allow_html=True)

st.markdown("""
I'm always interested in connecting with people working on meaningful projects. Feel free to reach out:

- **Email**: Available upon request
- **LinkedIn**: [Connect on LinkedIn](#) *(Link to be added)*
- **GitHub**: [View my projects](#) *(Link to be added)*
""")

st.markdown("---")

st.caption("Professional Portfolio • 2025")
