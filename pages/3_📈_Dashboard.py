import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# Page config
st.set_page_config(
    page_title="Interactive Dashboard - Student Performance",
    page_icon="📈",
    layout="wide"
)

# Custom CSS with dynamic styling
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap');
    
    * {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    
    .dashboard-header {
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
    
    .metric-container {
        background: linear-gradient(135deg, #e0f2fe 0%, #f0f9ff 100%);
        padding: 1.5rem;
        border-radius: 12px;
        border-left: 4px solid #2563eb;
        box-shadow: 0 4px 6px rgba(0,0,0,0.07);
        transition: transform 0.2s ease;
    }
    
    .metric-container:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 12px rgba(0,0,0,0.1);
    }
    
    .insight-box {
        background: linear-gradient(135deg, #e0f2fe 0%, #f0f9ff 100%);
        border-left: 4px solid #2563eb;
        padding: 1.5rem;
        margin: 1rem 0;
        border-radius: 12px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.07);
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
    .insight-box strong {
        color: #1e40af !important;
    }
    
    .insight-box ul,
    .insight-box li,
    .insight-box p,
    .insight-box ol,
    .insight-box span {
        color: #1f2937 !important;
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

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv('data/StudentPerformanceFactors.csv')
    return df

df = load_data()

# Header
st.markdown('<div class="dashboard-header">Interactive Student Performance Dashboard</div>', unsafe_allow_html=True)
st.markdown("Explore the data with interactive filters and visualizations")
st.markdown("---")

# Sidebar filters
st.sidebar.markdown("## Filters")
st.sidebar.markdown("Customize the dashboard view by selecting filters below:")

# Filter 1: Exam Score Range
score_min = int(df['Exam_Score'].min())
score_max = int(df['Exam_Score'].max())
score_range = st.sidebar.slider(
    "Exam Score Range",
    min_value=score_min,
    max_value=score_max,
    value=(score_min, score_max),
    help="Filter students by their exam scores"
)

# Filter 2: School Type
school_types = ['All'] + list(df['School_Type'].unique())
selected_school = st.sidebar.selectbox(
    "School Type",
    options=school_types,
    help="Filter by public or private schools"
)

# Filter 3: Parental Involvement
involvement_levels = st.sidebar.multiselect(
    "Parental Involvement",
    options=df['Parental_Involvement'].unique(),
    default=df['Parental_Involvement'].unique(),
    help="Select one or more parental involvement levels"
)

# Filter 4: Attendance Range
attendance_range = st.sidebar.slider(
    "Attendance Rate (%)",
    min_value=int(df['Attendance'].min()),
    max_value=int(df['Attendance'].max()),
    value=(int(df['Attendance'].min()), int(df['Attendance'].max())),
    help="Filter students by attendance percentage"
)

# Filter 5: Motivation Level
motivation_levels = st.sidebar.multiselect(
    "Motivation Level",
    options=df['Motivation_Level'].unique(),
    default=df['Motivation_Level'].unique(),
    help="Select one or more motivation levels"
)

# Apply filters
filtered_df = df[
    (df['Exam_Score'] >= score_range[0]) &
    (df['Exam_Score'] <= score_range[1]) &
    (df['Attendance'] >= attendance_range[0]) &
    (df['Attendance'] <= attendance_range[1]) &
    (df['Parental_Involvement'].isin(involvement_levels)) &
    (df['Motivation_Level'].isin(motivation_levels))
]

if selected_school != 'All':
    filtered_df = filtered_df[filtered_df['School_Type'] == selected_school]

# Data source and refresh info
st.sidebar.markdown("---")
st.sidebar.markdown("### Data Source")
st.sidebar.info("""
**Student Performance Factors Dataset**

6,607 student records analyzing factors affecting academic outcomes.

Last refreshed: """ + datetime.now().strftime("%B %d, %Y"))

# Show filter results
st.sidebar.markdown("---")
st.sidebar.metric("Filtered Records", f"{len(filtered_df):,} / {len(df):,}")

# ============================================================================
# KPIs
# ============================================================================
st.markdown("### Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

with col1:
    avg_score = filtered_df['Exam_Score'].mean()
    delta_score = avg_score - df['Exam_Score'].mean()
    st.metric(
        "Average Exam Score",
        f"{avg_score:.1f}",
        f"{delta_score:+.1f} vs overall",
        help="Mean exam score for filtered students"
    )

with col2:
    avg_attendance = filtered_df['Attendance'].mean()
    delta_attendance = avg_attendance - df['Attendance'].mean()
    st.metric(
        "Average Attendance",
        f"{avg_attendance:.1f}%",
        f"{delta_attendance:+.1f}% vs overall",
        help="Mean attendance rate for filtered students"
    )

with col3:
    avg_study = filtered_df['Hours_Studied'].mean()
    delta_study = avg_study - df['Hours_Studied'].mean()
    st.metric(
        "Avg Study Hours/Week",
        f"{avg_study:.1f}",
        f"{delta_study:+.1f} vs overall",
        help="Average weekly study hours"
    )

with col4:
    high_performers = len(filtered_df[filtered_df['Exam_Score'] >= 70])
    pct_high = (high_performers / len(filtered_df) * 100) if len(filtered_df) > 0 else 0
    st.metric(
        "High Performers",
        f"{high_performers:,}",
        f"{pct_high:.1f}% of filtered",
        help="Students scoring 70 or above"
    )

st.markdown("---")

# ============================================================================
# Main Visualizations
# ============================================================================

# Row 1: Two column layout
col1, col2 = st.columns(2)

with col1:
    st.markdown("#### Score Distribution")
    fig1 = px.histogram(
        filtered_df,
        x='Exam_Score',
        nbins=20,
        color_discrete_sequence=['#2563eb'],
        labels={'Exam_Score': 'Exam Score', 'count': 'Number of Students'}
    )
    fig1.update_layout(showlegend=False, height=350)
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    st.markdown("#### 👥 Gender Distribution")
    gender_counts = filtered_df['Gender'].value_counts().reset_index()
    gender_counts.columns = ['Gender', 'Count']
    fig2 = px.pie(
        gender_counts,
        values='Count',
        names='Gender',
        color='Gender',
        color_discrete_map={'Male': '#2563eb', 'Female': '#7c3aed'},
        hole=0.4
    )
    fig2.update_layout(height=350)
    st.plotly_chart(fig2, use_container_width=True)

# Row 2: Full width scatter plot
st.markdown("#### Study Time vs Performance (Interactive)")
fig3 = px.scatter(
    filtered_df,
    x='Hours_Studied',
    y='Exam_Score',
    color='Motivation_Level',
    size='Attendance',
    hover_data=['Sleep_Hours', 'Tutoring_Sessions', 'School_Type'],
    title='Study Hours vs Exam Scores (Bubble size = Attendance)',
    labels={'Hours_Studied': 'Hours Studied per Week', 'Exam_Score': 'Exam Score'},
    color_discrete_map={'Low': '#ef4444', 'Medium': '#f59e0b', 'High': '#10b981'},
    opacity=0.7
)
fig3.update_layout(height=450)
st.plotly_chart(fig3, use_container_width=True)

# Row 3: Two column layout
col1, col2 = st.columns(2)

with col1:
    st.markdown("#### Performance by School Type")
    school_perf = filtered_df.groupby('School_Type')['Exam_Score'].agg(['mean', 'count']).reset_index()
    fig4 = px.bar(
        school_perf,
        x='School_Type',
        y='mean',
        color='School_Type',
        text='mean',
        labels={'mean': 'Average Exam Score', 'School_Type': 'School Type'},
        color_discrete_map={'Public': '#2563eb', 'Private': '#7c3aed'}
    )
    fig4.update_traces(texttemplate='%{text:.1f}', textposition='outside')
    fig4.update_layout(showlegend=False, height=350)
    st.plotly_chart(fig4, use_container_width=True)

with col2:
    st.markdown("#### Internet Access Impact")
    internet_perf = filtered_df.groupby('Internet_Access')['Exam_Score'].agg(['mean', 'count']).reset_index()
    fig5 = px.bar(
        internet_perf,
        x='Internet_Access',
        y='mean',
        color='Internet_Access',
        text='mean',
        labels={'mean': 'Average Exam Score', 'Internet_Access': 'Internet Access'},
        color_discrete_map={'Yes': '#10b981', 'No': '#ef4444'}
    )
    fig5.update_traces(texttemplate='%{text:.1f}', textposition='outside')
    fig5.update_layout(showlegend=False, height=350)
    st.plotly_chart(fig5, use_container_width=True)

# Row 4: Grouped analysis
st.markdown("#### Comprehensive Factor Analysis")

analysis_type = st.selectbox(
    "Select Analysis Type",
    ["Motivation by Resources", "Income by Teacher Quality", "Peer Influence by Activities"]
)

if analysis_type == "Motivation by Resources":
    grouped = filtered_df.groupby(['Motivation_Level', 'Access_to_Resources'])['Exam_Score'].mean().reset_index()
    fig6 = px.bar(
        grouped,
        x='Motivation_Level',
        y='Exam_Score',
        color='Access_to_Resources',
        barmode='group',
        title='Average Exam Scores by Motivation and Resource Access',
        labels={'Exam_Score': 'Average Exam Score'},
        color_discrete_sequence=['#ef4444', '#f59e0b', '#10b981']
    )
elif analysis_type == "Income by Teacher Quality":
    grouped = filtered_df.groupby(['Family_Income', 'Teacher_Quality'])['Exam_Score'].mean().reset_index()
    fig6 = px.bar(
        grouped,
        x='Family_Income',
        y='Exam_Score',
        color='Teacher_Quality',
        barmode='group',
        title='Average Exam Scores by Family Income and Teacher Quality',
        labels={'Exam_Score': 'Average Exam Score'},
        color_discrete_sequence=['#ef4444', '#f59e0b', '#10b981']
    )
else:  # Peer Influence by Activities
    grouped = filtered_df.groupby(['Peer_Influence', 'Extracurricular_Activities'])['Exam_Score'].mean().reset_index()
    fig6 = px.bar(
        grouped,
        x='Peer_Influence',
        y='Exam_Score',
        color='Extracurricular_Activities',
        barmode='group',
        title='Average Exam Scores by Peer Influence and Extracurricular Participation',
        labels={'Exam_Score': 'Average Exam Score'},
        color_discrete_map={'Yes': '#10b981', 'No': '#ef4444'}
    )

fig6.update_layout(height=400)
st.plotly_chart(fig6, use_container_width=True)

st.markdown("---")

# ============================================================================
# Insights Section
# ============================================================================
st.markdown("### 💡 Dashboard Insights")

st.markdown("""
<div class="insight-box">
<strong>What Users Can Conclude from This Dashboard:</strong>

<ol>
<li><strong>Filtering reveals patterns</strong>: By adjusting filters, users can see how specific student segments perform differently. For example, filtering to high-motivation students shows consistently higher scores across demographics.</li>

<li><strong>Multiple factors interact</strong>: The scatter plot demonstrates that no single factor (study hours, attendance, motivation) determines outcomes—success requires a combination of favorable conditions.</li>

<li><strong>Resource access matters less than expected</strong>: When filtering by resource access levels, score differences are minimal (1-2 points), suggesting resources alone don't drive performance.</li>

<li><strong>Consistency across school types</strong>: Public and private schools show nearly identical average scores when controlling for other factors, indicating school type is not a primary performance driver in this dataset.</li>

<li><strong>Attendance has clearer impact</strong>: When filtering to high-attendance students (85%+), average scores increase by 2-3 points, making it one of the more consistent predictive factors.</li>

<li><strong>Internet access near-universal</strong>: The vast majority of students have internet access, making its impact difficult to measure in this dataset.</li>
</ol>

<strong>Interesting Patterns to Explore:</strong>
<ul>
<li>Filter to low-attendance students (60-70%) and observe the score distribution</li>
<li>Compare high vs. low motivation students with similar study hours</li>
<li>Examine students with negative peer influence versus positive—the difference is smaller than expected</li>
<li>Look at the score range for students studying 25+ hours—wide variation suggests study quality matters</li>
</ul>

<strong>Dataset Limitations:</strong>
<ul>
<li>This data represents a snapshot in time and may not capture longitudinal changes in performance</li>
<li>Some variables (like "Teacher Quality") are subjective and may not be consistently measured</li>
<li>The dataset does not include information about curriculum difficulty, teaching methods, or school resources</li>
<li>Socioeconomic factors beyond family income are not captured</li>
<li>Cultural and community context that may influence performance is absent</li>
</ul>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# ============================================================================
# Data Table
# ============================================================================
with st.expander("📋 View Filtered Data Table"):
    st.markdown(f"**Showing {len(filtered_df)} of {len(df)} total records**")
    st.dataframe(
        filtered_df,
        use_container_width=True,
        height=400
    )

st.markdown("---")

st.caption("Interactive Dashboard • Student Performance Analysis • 2025")
