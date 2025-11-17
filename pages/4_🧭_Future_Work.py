import streamlit as st

# Page config
st.set_page_config(
    page_title="Future Work - Project Roadmap",
    page_icon="🧭",
    layout="wide"
)

# Custom CSS with dynamic styling
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap');
    
    * {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    
    .future-header {
        font-size: 2.75rem;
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
    
    .future-item {
        background: linear-gradient(135deg, #e0f2fe 0%, #f0f9ff 100%);
        border-left: 4px solid #2563eb;
        padding: 1.5rem;
        margin: 1rem 0;
        border-radius: 12px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.07);
        transition: transform 0.2s ease;
    }
    
    .future-item:hover {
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
    
    /* Force dark text in future-item boxes - be very explicit */
    .future-item,
    .future-item *,
    .future-item p,
    .future-item li,
    .future-item ul,
    .future-item ol,
    .future-item span,
    .future-item div {
        color: #1f2937 !important;
    }
    
    .future-item strong {
        color: #1e40af !important;
        font-weight: 700 !important;
    }
    
    .future-item h3 {
        color: #1e40af !important;
        margin-top: 0;
        font-weight: 700 !important;
    }
    
    .reflection-box {
        background: linear-gradient(135deg, #fef3c7 0%, #fef9e6 100%);
        border-left: 4px solid #f59e0b;
        padding: 1.5rem;
        margin: 1rem 0;
        border-radius: 12px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.07);
    }
    
    /* Force dark text in reflection boxes - be very explicit */
    .reflection-box,
    .reflection-box *,
    .reflection-box p,
    .reflection-box li,
    .reflection-box ul,
    .reflection-box ol,
    .reflection-box span,
    .reflection-box div {
        color: #1f2937 !important;
    }
    
    .reflection-box strong {
        color: #d97706 !important;
        font-weight: 700 !important;
    }
    
    .reflection-box h3 {
        color: #d97706 !important;
        margin-top: 0;
        font-weight: 700 !important;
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

# Header
st.markdown('<div class="future-header">Future Work & Reflections</div>', unsafe_allow_html=True)
st.markdown("Planned enhancements and key learnings")
st.markdown("---")

# ============================================================================
# Future Work Section
# ============================================================================
st.markdown('<div class="section-title">Planned Enhancements</div>', unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="future-item">
    <h3>1. Predictive Analytics</h3>
    <strong>Goal:</strong> Implement ML models to predict student performance and enable early intervention.
    <br><br>
    <strong>Approach:</strong> Train Random Forest models, add "what-if" simulator, visualize feature importance.
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="future-item">
    <h3>2. Accessibility Audit</h3>
    <strong>Goal:</strong> Achieve full WCAG 2.1 AA compliance and improve screen reader support.
    <br><br>
    <strong>Approach:</strong> Add ARIA labels, keyboard navigation, high-contrast themes, plain-language summaries.
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="future-item">
    <h3>3. Real-Time Data</h3>
    <strong>Goal:</strong> Connect to live data sources with automated refresh capabilities.
    <br><br>
    <strong>Approach:</strong> Set up PostgreSQL database, create ETL pipeline, add data quality checks.
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# Additional enhancements
col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="future-item">
    <h3>4. Export & Reporting</h3>
    Enable PDF reports, CSV exports, and chart downloads for sharing insights with stakeholders.
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="future-item">
    <h3>5. Multi-Dataset Comparison</h3>
    Compare performance across schools, districts, or time periods with statistical significance testing.
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# Enhancement 1
st.markdown("""
<div class="future-item">
<h3>1. 📊 Advanced Predictive Analytics</h3>

<strong>What:</strong> Implement machine learning models to predict student exam scores based on behavioral and demographic factors.

<strong>Why:</strong> Current analysis is descriptive—showing what happened. Predictive models would enable early intervention by identifying at-risk students before they struggle.

<strong>How:</strong>
<ul>
<li>Train Random Forest and Gradient Boosting models on the existing features</li>
<li>Create a "What-if" simulator where users can adjust factors (study hours, attendance) to see predicted score changes</li>
<li>Add feature importance visualization to show which factors most influence predictions</li>
<li>Include confidence intervals and model accuracy metrics for transparency</li>
</ul>

<strong>Expected Impact:</strong> Provide actionable insights for educators and administrators to allocate support resources effectively.
</div>
""", unsafe_allow_html=True)

# Enhancement 2
st.markdown("""
<div class="future-item">
<h3>2. ♿ Comprehensive Accessibility Audit & Improvements</h3>

<strong>What:</strong> Conduct a full WCAG 2.1 AA accessibility audit and implement improvements for users with disabilities.

<strong>Why:</strong> While current visualizations use color-blind-safe palettes, the app could be more accessible for screen reader users, keyboard-only navigation, and users with cognitive differences.

<strong>How:</strong>
<ul>
<li>Add detailed ARIA labels and descriptions to all interactive charts</li>
<li>Implement keyboard-only navigation for all dashboard filters and controls</li>
<li>Create a "Screen Reader Mode" that presents chart data in structured table format</li>
<li>Add adjustable font sizes and high-contrast theme toggle</li>
<li>Include plain-language data summaries alongside each visualization</li>
<li>Test with actual assistive technology users and incorporate feedback</li>
</ul>

<strong>Expected Impact:</strong> Make data insights available to a broader audience, demonstrating commitment to inclusive design.
</div>
""", unsafe_allow_html=True)

# Enhancement 3
st.markdown("""
<div class="future-item">
<h3>3. 🔄 Real-Time Data Integration & Refresh Pipeline</h3>

<strong>What:</strong> Connect the dashboard to a live data source or database with automated data refresh capabilities.

<strong>Why:</strong> Currently using a static CSV file limits the dashboard's utility for ongoing monitoring and decision-making.

<strong>How:</strong>
<ul>
<li>Set up a PostgreSQL or SQLite database to store student performance data</li>
<li>Create an ETL pipeline using Python to ingest new data automatically (daily or weekly)</li>
<li>Add data validation and quality checks to ensure incoming data meets standards</li>
<li>Implement caching strategy for improved performance with larger datasets</li>
<li>Add a "Data Freshness" indicator showing when data was last updated</li>
<li>Create an admin interface for authorized users to upload new data files</li>
</ul>

<strong>Expected Impact:</strong> Transform from a one-time analysis to an operational dashboard used for continuous monitoring.
</div>
""", unsafe_allow_html=True)

# Enhancement 4
st.markdown("""
<div class="future-item">
<h3>4. 📥 Export & Reporting Capabilities</h3>

<strong>What:</strong> Enable users to export filtered data, charts, and generate automated PDF reports.

<strong>Why:</strong> Educators and administrators need to share insights with stakeholders who may not access the dashboard directly.

<strong>How:</strong>
<ul>
<li>Add "Download as CSV" buttons for filtered datasets</li>
<li>Implement chart export (PNG, SVG, PDF formats)</li>
<li>Create a "Generate Report" feature that compiles selected charts and insights into a PDF</li>
<li>Allow users to add custom annotations and notes to exported reports</li>
<li>Include metadata (filters applied, date range, data source) in all exports</li>
</ul>

<strong>Expected Impact:</strong> Facilitate data-driven conversations and decision-making across organizations.
</div>
""", unsafe_allow_html=True)

# Enhancement 5
st.markdown("""
<div class="future-item">
<h3>5. 🌐 Multi-Dataset Comparison Tool</h3>

<strong>What:</strong> Expand the platform to compare student performance across different schools, districts, or time periods.

<strong>Why:</strong> Context matters in education data—comparing a single school's performance to district or national averages provides more meaningful insights.

<strong>How:</strong>
<ul>
<li>Design a data schema that allows multiple datasets to coexist</li>
<li>Create a dataset selector that lets users choose which schools/years to analyze</li>
<li>Build comparison visualizations (side-by-side charts, benchmark lines)</li>
<li>Add statistical significance testing to determine if observed differences are meaningful</li>
<li>Include demographic normalization to enable fair comparisons between different student populations</li>
</ul>

<strong>Expected Impact:</strong> Enable district administrators to identify high-performing schools and share best practices.
</div>
""", unsafe_allow_html=True)

# Enhancement 6
st.markdown("""
<div class="future-item">
<h3>6. 🎨 A/B Testing for Visualization Effectiveness</h3>

<strong>What:</strong> Conduct user research to test different visualization approaches and layouts.

<strong>Why:</strong> While current visualizations follow best practices, user testing would reveal which approaches actually help users understand the data best.

<strong>How:</strong>
<ul>
<li>Create 2-3 alternative versions of key dashboard sections</li>
<li>Recruit education professionals and students to participate in usability studies</li>
<li>Measure comprehension (can users answer questions about the data?), efficiency (how quickly?), and preference</li>
<li>Use eye-tracking to understand where users focus attention</li>
<li>Iterate based on findings and implement the most effective designs</li>
</ul>

<strong>Expected Impact:</strong> Evidence-based design decisions that improve user understanding and engagement.
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# ============================================================================
# Reflection Section
# ============================================================================
st.markdown('<div class="section-title">Development Reflections</div>', unsafe_allow_html=True)

st.markdown("""
This section documents key changes and learnings from the initial concept to the final implementation.
""")

st.markdown("""
<div class="reflection-box">
<h3>What Changed from the Initial Plan?</h3>

<strong>1. Dataset Selection</strong>
<ul>
<li><strong>Initial Plan:</strong> Use fantasy football statistics (Lab 4.3 dataset)</li>
<li><strong>Final Implementation:</strong> Switched to Student Performance Factors dataset</li>
<li><strong>Reason:</strong> Wanted to work with data that has more social impact and aligns better with my goal of using data to improve communities</li>
<li><strong>Learning:</strong> Choosing a dataset you care about makes the analysis more meaningful and the storytelling more authentic</li>
</ul>

<strong>2. Visualization Complexity</strong>
<ul>
<li><strong>Initial Plan:</strong> Focus on static charts with basic interactivity</li>
<li><strong>Final Implementation:</strong> Heavily emphasized interactive Plotly charts with hover details, filtering, and dynamic updates</li>
<li><strong>Reason:</strong> Realized that interactivity dramatically increases user engagement and allows exploration of different perspectives on the data</li>
<li><strong>Learning:</strong> Interactive dashboards require more development time but provide exponentially more value to users</li>
</ul>

<strong>3. Ethics Integration</strong>
<ul>
<li><strong>Initial Plan:</strong> Add a brief ethics note at the end</li>
<li><strong>Final Implementation:</strong> Integrated ethical considerations throughout—in the EDA intro, in insights, and in limitations discussions</li>
<li><strong>Reason:</strong> Working with student data made me more aware of the responsibility to present information fairly and acknowledge limitations</li>
<li><strong>Learning:</strong> Ethics isn't a checkbox—it should inform every stage of data work, from visualization choices to interpretation</li>
</ul>

<strong>4. Narrative Structure</strong>
<ul>
<li><strong>Initial Plan:</strong> Present all charts at once with brief descriptions</li>
<li><strong>Final Implementation:</strong> Each chart tells a story by answering a specific research question, with "How to Read" guides and detailed observations</li>
<li><strong>Reason:</strong> Wanted to make the analysis accessible to non-technical users, including educators and parents who might benefit from the insights</li>
<li><strong>Learning:</strong> Data storytelling requires meeting users where they are—not everyone has the same data literacy background</li>
</ul>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="reflection-box">
<h3>Technical Challenges & Solutions</h3>

<strong>1. Performance with Large Datasets</strong>
<ul>
<li><strong>Challenge:</strong> 6,600+ rows caused slow re-renders when filters changed</li>
<li><strong>Solution:</strong> Implemented Streamlit's @st.cache_data decorator to cache data loading and computations</li>
<li><strong>Impact:</strong> Reduced page load time from 3-4 seconds to under 1 second</li>
</ul>

<strong>2. Color Accessibility</strong>
<ul>
<li><strong>Challenge:</strong> Initial color schemes failed colorblind accessibility checks</li>
<li><strong>Solution:</strong> Adopted a consistent palette using Cobalt Color Blind Safe colors and tested with simulators</li>
<li><strong>Impact:</strong> All visualizations now work for users with deuteranopia and protanopia</li>
</ul>

<strong>3. Filter State Management</strong>
<ul>
<li><strong>Challenge:</strong> Multiple filters needed to work together without causing conflicts or unexpected behavior</li>
<li><strong>Solution:</strong> Used pandas boolean masking to apply filters incrementally and tested edge cases (no matching records, etc.)</li>
<li><strong>Impact:</strong> Users can confidently combine filters without worrying about breaking the dashboard</li>
</ul>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="reflection-box">
<h3>What I Would Do Differently</h3>

<strong>1. Start with User Research</strong>
<ul>
<li>I built visualizations based on what I thought would be interesting, but I would ideally interview potential users (teachers, administrators) first to understand their specific questions and pain points</li>
</ul>

<strong>2. Document As I Go</strong>
<ul>
<li>I wrote most of the explanatory text after completing the visualizations. Starting with a documentation-first approach would ensure every chart has a clear purpose from the beginning</li>
</ul>

<strong>3. Include More Statistical Testing</strong>
<ul>
<li>While I note correlations and patterns, I didn't include formal statistical tests (t-tests, ANOVA) to determine if observed differences are statistically significant. This would strengthen the insights</li>
</ul>

<strong>4. Create a Data Quality Dashboard</strong>
<ul>
<li>I discovered missing values and data quality issues during development. A dedicated data quality section would help users understand what data limitations exist</li>
</ul>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# ============================================================================
# Skills Demonstrated
# ============================================================================
st.markdown('<div class="section-title">🎓 Skills Demonstrated in This Portfolio</div>', unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    **Technical Skills**
    - Python programming (Pandas, NumPy, Matplotlib)
    - Data visualization (Plotly, Seaborn)
    - Web development (Streamlit framework)
    - Data cleaning and preprocessing
    - Statistical analysis and correlation
    - Git version control
    """)

with col2:
    st.markdown("""
    **Professional Skills**
    - Data storytelling and communication
    - User experience (UX) design
    - Accessibility considerations
    - Ethical data practices
    - Documentation and explanation
    - Product thinking (user needs first)
    """)

st.markdown("---")

# ============================================================================
# Call to Action
# ============================================================================
st.markdown('<div class="section-title">Let\'s Connect</div>', unsafe_allow_html=True)

st.markdown("""
I'm actively seeking **product management internships and entry-level roles** where I can combine technical skills with user-centered thinking to build products that matter.

If you're working on education technology, data products, or community-focused applications, I'd love to chat about how I can contribute to your team.

**What I Bring:**
- Technical foundation in computer science with hands-on data analysis experience
- Four years of entrepreneurial experience building relationships and managing operations
- Demonstrated ability to translate complex data into actionable insights
- Commitment to accessibility, ethics, and user-centered design
- Bilingual (English/Spanish) with strong public speaking and presentation skills

**Next Steps:**
- View my other projects on [GitHub](#)
- Connect with me on [LinkedIn](#)
- Read more about my background on the [Bio page](/1_📄_Bio)
""")

st.markdown("---")

st.caption("Future Work & Reflections • 2025")
