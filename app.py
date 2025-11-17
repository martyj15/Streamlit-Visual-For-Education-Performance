import streamlit as st

# Page config
st.set_page_config(
    page_title="Martin Jimenez - Portfolio & Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS with dynamic, modern styling
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap');
    
    * {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    
    .main-header {
        font-size: 3.5rem;
        font-weight: 800;
        background: linear-gradient(135deg, #2563eb 0%, #7c3aed 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 1rem;
        letter-spacing: -0.02em;
        animation: fadeInUp 0.8s ease-out;
    }
    
    .sub-header {
        font-size: 1.5rem;
        color: #64748b;
        margin-bottom: 2rem;
        font-weight: 400;
        animation: fadeInUp 1s ease-out;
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
    
    /* Force all markdown text to be white/light for readability */
    [data-testid="stMarkdownContainer"] ul,
    [data-testid="stMarkdownContainer"] li,
    [data-testid="stMarkdownContainer"] p,
    [data-testid="stMarkdownContainer"] ol,
    [data-testid="stMarkdownContainer"] span {
        color: #ffffff !important;
    }
    
    /* Info boxes (blue) also need white text for contrast */
    [data-testid="stAlert"] p,
    [data-testid="stAlert"] li,
    [data-testid="stAlert"] ul,
    [data-testid="stAlert"] strong,
    [data-testid="stAlert"] span,
    [data-testid="stAlert"] * {
        color: #ffffff !important;
    }
    </style>
""", unsafe_allow_html=True)

# Sidebar navigation
with st.sidebar:
    st.title("📊 Portfolio Navigation")
    st.markdown("---")
    st.markdown("""
    **Martin Jimenez**  
    Computer Science Senior  
    Metropolitan State University of Denver
    """)
    st.markdown("---")
    st.info("Use the pages menu above to navigate through the portfolio sections.")

# Main content
st.markdown('<div class="main-header">Welcome to My Analytics Portfolio</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Exploring Student Performance Data Through Visualization</div>', unsafe_allow_html=True)

st.markdown("---")

# Introduction
col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("### 👋 About This Portfolio")
    st.markdown("""
    This multi-page Streamlit application serves as both a professional portfolio and 
    an analytics product showcasing data exploration, visualization, and dashboard 
    development skills.
    
    **What You'll Find Here:**
    - **📄 Bio**: Professional background, skills, and visualization philosophy
    - **📊 EDA Gallery**: Exploratory data analysis with diverse chart types
    - **📈 Dashboard**: Interactive data exploration with filters and insights
    - **🧭 Future Work**: Planned enhancements and reflections
    """)

with col2:
    st.markdown("### 📚 Dataset")
    st.info("""
    **Student Performance Factors**
    
    - **Records**: 6,608 students
    - **Features**: 20 variables
    - **Focus**: Academic outcomes and contributing factors
    """)

st.markdown("---")

# Quick stats
st.markdown('<div class="section-title">Portfolio Overview</div>', unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Chart Types", "6+", help="Different visualization types in EDA Gallery")

with col2:
    st.metric("Interactive Visuals", "8+", help="Charts with hover details and filters")

with col3:
    st.metric("Dashboard Filters", "5", help="Interactive controls for data exploration")

with col4:
    st.metric("Data Points", "6,608", help="Total student records analyzed")

st.markdown("---")

# Getting started
st.markdown('<div class="section-title">Getting Started</div>', unsafe_allow_html=True)

st.markdown("""
Use the **sidebar** or the **pages menu** (☰ in the top left) to navigate through the portfolio sections:

1. **Start with the Bio page** to learn about my background and visualization philosophy
2. **Explore the EDA Gallery** to see diverse chart types and analytical insights
3. **Interact with the Dashboard** to filter and explore the data yourself
4. **Review Future Work** to see planned enhancements and project reflections

Each page includes clear explanations, accessibility considerations, and ethical notes about 
working with student data.
""")

st.markdown("---")

st.caption("Data Analysis Portfolio • 2025")
