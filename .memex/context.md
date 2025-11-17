# Project Rules: Streamlit Portfolio Analytics Showcase

## Project Overview
This is a multi-page Streamlit application serving as both a professional portfolio and an analytics product. It analyzes student performance factors for 6,607 students across 20 variables, demonstrating data analysis, visualization, and dashboard development skills.

**Owner**: Martin Jimenez (CS Senior, MSU Denver)  
**Purpose**: Educational portfolio project showcasing data science and product thinking skills  
**Tech Stack**: Python 3.12, Streamlit 1.51.0, Plotly, Pandas, NumPy
**Design**: Modern, dynamic styling with gradient headers and smooth animations

## Architecture & Structure

### File Organization
```
streamlit_portfolio_analytics_showcase/
├── app.py                          # Home page (navigation hub)
├── pages/                          # Streamlit multi-page pattern
│   ├── 1_📄_Bio.py                # Professional background with profile image
│   ├── 2_📊_Charts_Gallery.py     # EDA with 6 chart types
│   ├── 3_📈_Dashboard.py          # Interactive analytics
│   └── 4_🧭_Future_Work.py        # Roadmap & reflections (condensed)
├── data/
│   └── StudentPerformanceFactors.csv  # 6,607 student records
├── assets/
│   └── profile.jpg                 # Martin's professional headshot
├── .venv/                          # Python 3.12 virtual environment
├── CHANGES.md                      # Visual update documentation
└── [documentation files]
```

### Multi-Page Pattern
- Use Streamlit's built-in `pages/` folder for automatic navigation
- Page files MUST start with number prefix: `1_`, `2_`, `3_`, etc.
- Emojis in filenames create visual navigation: `1_📄_Bio.py`
- Each page sets own `st.set_page_config()` for title and icon
- **Important**: Emojis ONLY in filenames, removed from all UI text

## Critical Bug Fixes

### Charts Gallery - Trendline Error
**Issue**: `trendline='ols'` parameter requires statsmodels (not installed)  
**Solution**: Remove `trendline='ols'` from scatter plots  
**Line**: Charts_Gallery.py, line ~143

### Dark Mode Text Visibility
**Issue**: Streamlit switches text to white in dark mode, making it invisible in colored boxes  
**Solution**: Force text color with `!important` flag in CSS:
```css
.box-class ul, .box-class li, .box-class p, .box-class ol {
    color: #334155 !important;
}
```

### Profile Image Display
**Location**: `assets/profile.jpg`  
**Implementation**: 
```python
try:
    st.image("assets/profile.jpg", use_container_width=True)
except:
    st.info("Add your profile image to assets/profile.jpg")
```

## Design System - Enhanced

### Modern Visual Style
Inspired by contemporary web design (Memex-style):
- **Gradient headers**: Linear gradient from blue to purple
- **Inter font**: Google Fonts import for professional typography
- **Smooth animations**: fadeInUp effect on page load
- **Hover interactions**: Lift and shadow on info boxes
- **Accent bars**: Gradient underlines on section titles

### Color Palette (Color-Blind Safe & Dark Mode Compatible)

#### Primary Colors
- **Gradient Headers**: `linear-gradient(135deg, #2563eb 0%, #7c3aed 100%)`
- **Section Titles**: `#1e40af` (Blue 800)
- **Accent Border**: `#3b82f6` (Blue 500)
- **Body Text (forced)**: `#334155 !important` (Slate 700) - overrides dark mode

#### Chart Colors
- **Success/High**: `#10b981` (Green)
- **Warning/Medium**: `#f59e0b` (Orange)
- **Danger/Low**: `#ef4444` (Red)

#### Backgrounds
- **Info Boxes**: `linear-gradient(135deg, #e0f2fe 0%, #f0f9ff 100%)`
- **Reflection Boxes**: `linear-gradient(135deg, #fef3c7 0%, #fef9e6 100%)`

### Enhanced CSS Pattern
Every page includes this modern CSS:
```python
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap');
    
    * {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    
    .main-header {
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
    
    .insight-box {
        background: linear-gradient(135deg, #e0f2fe 0%, #f0f9ff 100%);
        border-left: 4px solid #2563eb;
        padding: 1.5rem;
        margin: 1rem 0;
        border-radius: 12px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.07);
        transition: transform 0.2s ease;
    }
    
    .insight-box:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 12px rgba(0,0,0,0.1);
    }
    
    /* Critical: Force text color in dark mode */
    .insight-box ul, .insight-box li, .insight-box p, .insight-box ol {
        color: #334155 !important;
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
    </style>
""", unsafe_allow_html=True)
```

### Typography Hierarchy
- **Page Headers**: 2.75-3.5rem, weight 800, gradient text
- **Section Titles**: 2rem, weight 700, blue with gradient accent bar
- **Body Text**: 1rem (16px), 1.6 line height
- **Forced Colors**: All text in boxes uses `!important` to prevent dark mode override

### Visual Effects
- **Shadows**: `box-shadow: 0 4px 6px rgba(0,0,0,0.07)` (hover: 0 6px 12px)
- **Rounded Corners**: `border-radius: 12px` (increased from 8px)
- **Animations**: CSS keyframe animations for smooth page loads
- **Hover States**: `transform: translateY(-2px)` on hover
- **Gradient Accents**: Position absolute bars under section titles

## Data Management

### Dataset Specifications
- **File**: `data/StudentPerformanceFactors.csv`
- **Records**: 6,607 students
- **Features**: 20 variables
- **Missing Values**: Minimal (<100 records for 3 variables)

### Data Loading Pattern
```python
@st.cache_data
def load_data():
    df = pd.read_csv('data/StudentPerformanceFactors.csv')
    return df

df = load_data()
```

### Import Discipline
**Required imports only**:
```python
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import numpy as np
```
**Do NOT import**: matplotlib, seaborn (causes ModuleNotFoundError if unused)  
**Do NOT use**: `trendline='ols'` (requires statsmodels)

## Visualization Standards

### Chart Types (6 Required)
1. **Histogram** - Distribution analysis
2. **Scatter Plot** - Correlations (NO trendline parameter)
3. **Box Plot** - Group comparisons
4. **Bar Chart** - Category comparisons
5. **Heatmap** - Correlation matrix
6. **Grouped Bar Chart** - Multi-factor analysis

### Chart Requirements
Every chart MUST include:
1. **Research Question**: Clear question being explored
2. **"How to Read This Chart"**: In `st.expander()` (NO emoji)
3. **Observations**: 3-6 bullets in styled `<div class="insight-box">`
4. **Clear Labels**: Axes, legends, titles with units
5. **Color Encoding**: Meaningful colors

### Chart Pattern (Updated)
```python
st.markdown("**Research Question**: Question here?")

fig = px.scatter(df, x='col1', y='col2', color='col3')  # NO trendline
st.plotly_chart(fig, use_container_width=True)

with st.expander("How to Read This Chart"):
    st.markdown("...")

st.markdown("""
<div class="insight-box">
<strong>Key Observations:</strong>
<ul>
<li>Point 1</li>
</ul>
</div>
""", unsafe_allow_html=True)
```

## Dashboard Specifications

### Filters (5 Required) - NO Emojis
1. Exam Score Range
2. School Type
3. Parental Involvement
4. Attendance Range
5. Motivation Level

### KPIs (4 Required)
Display with delta comparison to overall dataset

## Emoji Policy

### WHERE to Use Emojis
- ✓ Filenames (required): `1_📄_Bio.py`
- ✓ Page icons: `st.set_page_config(page_icon="📊")`
- ✓ Built-in warnings: `st.warning()` (functional)

### WHERE NOT to Use Emojis
- ❌ Headers and titles
- ❌ Filter labels
- ❌ Expander titles
- ❌ Section names
- ❌ Navigation text

## Ethics & Accessibility

### Student Data Ethics
Required ethics warning on EDA page (NO emoji in bold):
```python
st.warning("""
**Ethics Note**: This dataset contains information about real students...
""")
```

### Accessibility Requirements
- ✅ Color-blind safe palettes
- ✅ WCAG AA contrast (4.5:1 minimum)
- ✅ Dark mode text forced with `!important`
- ✅ Clear labels on all charts
- ✅ Alt-text for images
- ✅ Plain-language explanations

## Technical Constraints

### Python Environment
- **Version**: Python 3.12 (NOT 3.14)
- **Package Manager**: uv or pip
- **Virtual Environment**: `.venv/`

### Dependencies
```
streamlit==1.51.0
pandas==2.3.3
plotly==6.4.0
numpy==2.3.5
```
**Removed**: matplotlib, seaborn (not needed)  
**Not installed**: statsmodels (don't use trendlines)

### Common Errors & Solutions
1. **ModuleNotFoundError**: Remove unused imports
2. **statsmodels error**: Remove `trendline='ols'` from scatter plots
3. **Dark mode text invisible**: Add `color: #334155 !important`
4. **SyntaxError apostrophes**: Escape with `\'` in HTML strings

## Footer Convention
**Standard footer** (NO Streamlit attribution):
```python
st.caption("[Page Name] • 2025")
```

## Deployment

### Streamlit Community Cloud
1. Push code to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect GitHub repository
4. Select branch and main file (`app.py`)
5. Click Deploy

### Requirements for Deployment
- ✅ `requirements.txt` in root
- ✅ `app.py` in root
- ✅ Data files in repo (if <100MB)
- ✅ `.streamlit/config.toml` for theme (optional)

## User Context

### Martin Jimenez Profile
- CS Senior at MSU Denver (graduation 2026)
- Former professional barber (4 years) → transitioning to product management
- Founding President, SHPE MSU Denver Chapter
- Product Designer & Front-End Lead at BREADCRUMBS
- Bilingual: English/Spanish
- Focus: Community impact through data

### Visualization Philosophy
1. **Clarity**: Immediately understandable, clean design
2. **Accessibility**: Color-blind safe, forced text colors, WCAG AA
3. **Ethics**: Fair representation, acknowledge limitations

## Project Status

**Version**: 1.2.0  
**Last Updated**: November 16, 2025  
**Status**: Production-ready with modern UI

### Recent Changes (v1.2)
- ✅ Added gradient headers and modern animations
- ✅ Fixed statsmodels/trendline error
- ✅ Implemented comprehensive dark mode text fixes
- ✅ Added profile image support
- ✅ Enhanced hover interactions
- ✅ Imported Inter font from Google
- ✅ Increased border radius to 12px
- ✅ Added gradient accent bars

### Known Issues
- Profile image requires manual file placement in `assets/profile.jpg`
- Some text boxes may still need `!important` color fixes
- Future Work page may still have long content (manual edit needed)

---

**Accessibility**: ✅ WCAG AA compliant  
**Dark Mode**: ✅ Text forced with !important  
**Color-Blind Safe**: ✅ Tested for deuteranopia, protanopia  
**Performance**: ✅ Optimized with @st.cache_data
