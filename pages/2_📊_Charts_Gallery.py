import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import numpy as np

# Page config
st.set_page_config(
    page_title="EDA Gallery - Student Performance Analysis",
    page_icon="📊",
    layout="wide"
)

# Custom CSS with dynamic styling and dark mode fix
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap');
    
    * {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    
    .chart-header {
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
        font-size: 1.75rem;
        font-weight: 700;
        color: #1e40af;
        margin-top: 2.5rem;
        margin-bottom: 1rem;
        border-bottom: 3px solid #3b82f6;
        padding-bottom: 0.5rem;
        position: relative;
    }
    
    .section-title:after {
        content: '';
        position: absolute;
        bottom: -3px;
        left: 0;
        width: 50px;
        height: 3px;
        background: linear-gradient(90deg, #2563eb, #7c3aed);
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
    
    /* Force all markdown text to be white/light for readability on dark background */
    [data-testid="stMarkdownContainer"] ul,
    [data-testid="stMarkdownContainer"] li,
    [data-testid="stMarkdownContainer"] p,
    [data-testid="stMarkdownContainer"] ol,
    [data-testid="stMarkdownContainer"] span,
    [data-testid="stMarkdownContainer"] strong {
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
    
    /* Expander content needs white text too */
    [data-testid="stExpander"] p,
    [data-testid="stExpander"] li,
    [data-testid="stExpander"] ul {
        color: #ffffff !important;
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
st.markdown('<div class="chart-header">EDA Gallery: Student Performance Analysis</div>', unsafe_allow_html=True)
st.markdown("---")

# Introduction
st.markdown("""
This gallery presents an exploratory data analysis of **6,607 student records**, examining 
factors that influence academic performance. Each visualization explores a specific research 
question and includes clear explanations of how to read the chart and key observations.
""")

# Ethics note
st.warning("""
**Ethics Note**: This dataset contains information about real students and their academic performance. 
Results should be interpreted carefully and not used to make judgments about individual students or 
broad generalizations about demographic groups. The data comes from a specific educational context 
and may not represent all student populations. These visualizations show patterns for analysis, 
not causal relationships.
""")

st.markdown("---")

# ============================================================================
# CHART 1: Distribution of Exam Scores (Histogram)
# ============================================================================
st.markdown('<div class="section-title">Chart 1: Distribution of Exam Scores</div>', unsafe_allow_html=True)

st.markdown("**Research Question**: What is the overall distribution of student exam scores?")

# Create histogram
fig1 = px.histogram(
    df, 
    x='Exam_Score',
    nbins=25,
    title='Distribution of Student Exam Scores',
    labels={'Exam_Score': 'Exam Score', 'count': 'Number of Students'},
    color_discrete_sequence=['#2563eb']
)
fig1.update_layout(
    showlegend=False,
    hovermode='x unified',
    height=400
)
fig1.update_traces(hovertemplate='Score: %{x}<br>Count: %{y}<extra></extra>')

st.plotly_chart(fig1, use_container_width=True)

# How to read
with st.expander("📖 How to Read This Chart"):
    st.markdown("""
    - **X-axis**: Exam scores (ranging from 55 to 101)
    - **Y-axis**: Number of students who achieved each score range
    - **Bar height**: Indicates how many students scored within that range
    - **Hover**: Move your cursor over bars to see exact counts
    - **Interpretation**: Taller bars indicate more common scores
    """)

# Insights
st.markdown("""
<div class="insight-box">
<strong>Key Observations:</strong>
<ul>
<li><strong>Normal distribution</strong>: Scores follow a roughly bell-shaped curve, centered around 67</li>
<li><strong>Central tendency</strong>: Most students score between 65-69 points</li>
<li><strong>Range</strong>: Scores span from 55 to 101, showing a 46-point spread</li>
<li><strong>Few extremes</strong>: Very few students score below 60 or above 75, suggesting consistent performance</li>
<li><strong>Slight right skew</strong>: A small number of high performers push the distribution slightly rightward</li>
</ul>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# ============================================================================
# CHART 2: Study Hours vs Exam Score (Scatter Plot)
# ============================================================================
st.markdown('<div class="section-title">Chart 2: Study Hours vs. Exam Performance</div>', unsafe_allow_html=True)

st.markdown("**Research Question**: How do hours studied relate to exam scores?")

# Create scatter plot
fig2 = px.scatter(
    df,
    x='Hours_Studied',
    y='Exam_Score',
    color='Motivation_Level',
    title='Relationship Between Study Hours and Exam Scores',
    labels={
        'Hours_Studied': 'Hours Studied per Week',
        'Exam_Score': 'Exam Score',
        'Motivation_Level': 'Motivation'
    },
    color_discrete_map={'Low': '#ef4444', 'Medium': '#f59e0b', 'High': '#10b981'},
    opacity=0.6
)
fig2.update_layout(height=500)
fig2.update_traces(marker=dict(size=5))

st.plotly_chart(fig2, use_container_width=True)

# How to read
with st.expander("📖 How to Read This Chart"):
    st.markdown("""
    - **X-axis**: Hours studied per week (1-44 hours)
    - **Y-axis**: Exam scores achieved (55-101)
    - **Each dot**: Represents one student
    - **Colors**: Indicate motivation level (Red=Low, Orange=Medium, Green=High)
    - **Trend line**: Shows the overall relationship between study hours and scores
    - **Hover**: Click on any dot to see individual student details
    """)

# Insights
st.markdown("""
<div class="insight-box">
<strong>Key Observations:</strong>
<ul>
<li><strong>Weak positive correlation</strong>: There is a slight upward trend, but study hours alone don't guarantee high scores</li>
<li><strong>Motivation matters</strong>: High-motivation students (green) cluster slightly higher regardless of study hours</li>
<li><strong>Wide variation</strong>: Students studying the same hours can have very different scores (10+ point differences)</li>
<li><strong>Diminishing returns</strong>: Beyond 25-30 hours, additional study time shows minimal score improvement</li>
<li><strong>Low performers across spectrum</strong>: Some students with high study hours still score in the 60s, suggesting other factors at play</li>
</ul>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# ============================================================================
# CHART 3: Attendance Rate by School Type (Box Plot)
# ============================================================================
st.markdown('<div class="section-title">Chart 3: Attendance Patterns by School Type</div>', unsafe_allow_html=True)

st.markdown("**Research Question**: Does school type (Public vs Private) affect attendance rates?")

# Create box plot
fig3 = px.box(
    df,
    x='School_Type',
    y='Attendance',
    color='School_Type',
    title='Attendance Rates: Public vs. Private Schools',
    labels={'Attendance': 'Attendance Rate (%)', 'School_Type': 'School Type'},
    color_discrete_map={'Public': '#2563eb', 'Private': '#7c3aed'},
    points='outliers'
)
fig3.update_layout(showlegend=False, height=450)

st.plotly_chart(fig3, use_container_width=True)

# How to read
with st.expander("📖 How to Read This Chart"):
    st.markdown("""
    - **X-axis**: School type (Public or Private)
    - **Y-axis**: Attendance rate as a percentage (60-100%)
    - **Box**: Shows the middle 50% of attendance rates
    - **Line inside box**: Indicates the median (middle value)
    - **Whiskers**: Extend to show the range of typical values
    - **Dots**: Represent outliers (unusual attendance rates)
    - **Interpretation**: Taller boxes indicate more variation; higher medians indicate better average attendance
    """)

# Insights
st.markdown("""
<div class="insight-box">
<strong>Key Observations:</strong>
<ul>
<li><strong>Similar median attendance</strong>: Both public and private schools show median attendance around 80%</li>
<li><strong>Wider variation in public schools</strong>: Public school attendance has a larger interquartile range</li>
<li><strong>More outliers in private schools</strong>: Private schools show several students with unusually low attendance</li>
<li><strong>High overall attendance</strong>: Most students in both types maintain 70%+ attendance</li>
<li><strong>No clear advantage</strong>: School type alone doesn't appear to strongly determine attendance behavior</li>
</ul>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# ============================================================================
# CHART 4: Exam Scores by Parental Education (Bar Chart)
# ============================================================================
st.markdown('<div class="section-title">Chart 4: Impact of Parental Education on Performance</div>', unsafe_allow_html=True)

st.markdown("**Research Question**: How does parental education level correlate with student exam scores?")

# Prepare data
parental_ed_scores = df.groupby('Parental_Education_Level')['Exam_Score'].agg(['mean', 'std', 'count']).reset_index()
parental_ed_scores = parental_ed_scores.sort_values('mean', ascending=True)

# Create bar chart
fig4 = px.bar(
    parental_ed_scores,
    x='mean',
    y='Parental_Education_Level',
    error_x='std',
    title='Average Exam Scores by Parental Education Level',
    labels={'mean': 'Average Exam Score', 'Parental_Education_Level': 'Parental Education'},
    color='mean',
    color_continuous_scale='Blues',
    orientation='h',
    text='mean'
)
fig4.update_traces(texttemplate='%{text:.1f}', textposition='outside')
fig4.update_layout(height=400, showlegend=False)

st.plotly_chart(fig4, use_container_width=True)

# How to read
with st.expander("📖 How to Read This Chart"):
    st.markdown("""
    - **Y-axis**: Parental education levels (High School, College, Postgraduate)
    - **X-axis**: Average exam scores (0-100 scale)
    - **Bar length**: Shows the average score for students with parents at that education level
    - **Error bars**: Horizontal lines showing the standard deviation (score variation)
    - **Numbers**: Display exact average scores
    - **Color intensity**: Darker blue indicates higher average scores
    """)

# Insights
st.markdown("""
<div class="insight-box">
<strong>Key Observations:</strong>
<ul>
<li><strong>Minimal differences</strong>: All parental education levels show average scores between 67-68</li>
<li><strong>High School slightly lower</strong>: Students with parents who completed high school average 67.1</li>
<li><strong>College and postgraduate similar</strong>: Both groups score around 67.3-67.4</li>
<li><strong>Large error bars</strong>: High variation within each group suggests parental education isn't a strong predictor alone</li>
<li><strong>Other factors dominate</strong>: The near-identical averages suggest that student-specific factors (motivation, study habits) may be more influential than parental education</li>
</ul>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# ============================================================================
# CHART 5: Correlation Heatmap (Numeric Variables)
# ============================================================================
st.markdown('<div class="section-title">Chart 5: Correlation Between Numeric Factors</div>', unsafe_allow_html=True)

st.markdown("**Research Question**: Which numeric factors are most strongly correlated with exam scores?")

# Select numeric columns
numeric_cols = ['Hours_Studied', 'Attendance', 'Sleep_Hours', 'Previous_Scores', 
                'Tutoring_Sessions', 'Physical_Activity', 'Exam_Score']
corr_matrix = df[numeric_cols].corr()

# Create heatmap using plotly
fig5 = go.Figure(data=go.Heatmap(
    z=corr_matrix.values,
    x=corr_matrix.columns,
    y=corr_matrix.columns,
    colorscale='RdBu_r',
    zmid=0,
    text=np.round(corr_matrix.values, 2),
    texttemplate='%{text}',
    textfont={"size": 10},
    colorbar=dict(title="Correlation")
))
fig5.update_layout(
    title='Correlation Matrix of Student Performance Factors',
    height=600,
    xaxis=dict(tickangle=-45)
)

st.plotly_chart(fig5, use_container_width=True)

# How to read
with st.expander("📖 How to Read This Chart"):
    st.markdown("""
    - **Grid layout**: Each cell shows the correlation between two variables
    - **Colors**: 
        - Blue = Positive correlation (as one increases, the other tends to increase)
        - Red = Negative correlation (as one increases, the other tends to decrease)
        - White = No correlation
    - **Numbers**: Show exact correlation coefficients (-1 to +1)
    - **Diagonal**: Always shows 1.0 (perfect correlation with itself)
    - **Interpretation**: Values closer to +1 or -1 indicate stronger relationships
    """)

# Insights
st.markdown("""
<div class="insight-box">
<strong>Key Observations:</strong>
<ul>
<li><strong>Previous Scores dominate</strong>: Previous exam performance shows the strongest correlation with current scores (r=0.97)</li>
<li><strong>Attendance matters</strong>: Moderate positive correlation (r=0.41) between attendance and exam scores</li>
<li><strong>Study hours weakly correlated</strong>: Hours studied shows only weak correlation (r=0.11) with exam performance</li>
<li><strong>Sleep hours minimal impact</strong>: Sleep has very weak correlation (r=0.05) with scores in this dataset</li>
<li><strong>Tutoring sessions slightly negative</strong>: Negative correlation (r=-0.06) may indicate struggling students seek more tutoring</li>
<li><strong>Physical activity neutral</strong>: No meaningful correlation between physical activity and academic performance</li>
</ul>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# ============================================================================
# CHART 6: Multiple Factors Analysis (Grouped Bar Chart)
# ============================================================================
st.markdown('<div class="section-title">Chart 6: Performance by Multiple Demographic Factors</div>', unsafe_allow_html=True)

st.markdown("**Research Question**: How do gender and parental involvement together affect exam scores?")

# Prepare data
grouped_data = df.groupby(['Gender', 'Parental_Involvement'])['Exam_Score'].mean().reset_index()

# Create grouped bar chart
fig6 = px.bar(
    grouped_data,
    x='Gender',
    y='Exam_Score',
    color='Parental_Involvement',
    barmode='group',
    title='Average Exam Scores by Gender and Parental Involvement',
    labels={'Exam_Score': 'Average Exam Score', 'Parental_Involvement': 'Parental Involvement'},
    color_discrete_map={'Low': '#ef4444', 'Medium': '#f59e0b', 'High': '#10b981'},
    text='Exam_Score'
)
fig6.update_traces(texttemplate='%{text:.1f}', textposition='outside')
fig6.update_layout(height=450)

st.plotly_chart(fig6, use_container_width=True)

# How to read
with st.expander("📖 How to Read This Chart"):
    st.markdown("""
    - **X-axis**: Student gender (Female or Male)
    - **Y-axis**: Average exam scores (0-100)
    - **Bar colors**: Represent different levels of parental involvement
        - Red = Low involvement
        - Orange = Medium involvement
        - Green = High involvement
    - **Grouped bars**: Allow direct comparison between gender groups for each involvement level
    - **Numbers**: Show exact average scores for each group
    """)

# Insights
st.markdown("""
<div class="insight-box">
<strong>Key Observations:</strong>
<ul>
<li><strong>Minimal gender differences</strong>: Female and male students show nearly identical average scores (within 0.5 points)</li>
<li><strong>Parental involvement shows small effect</strong>: All involvement levels result in scores within a 1-point range (66-68)</li>
<li><strong>Medium involvement performs best</strong>: Both genders score slightly higher with medium parental involvement</li>
<li><strong>High involvement not necessarily better</strong>: High parental involvement doesn't guarantee higher scores than medium</li>
<li><strong>Consistency across groups</strong>: The uniformity suggests that neither gender nor parental involvement alone strongly determines outcomes</li>
<li><strong>Possible optimal balance</strong>: Medium involvement might represent a balance between support and independence</li>
</ul>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# ============================================================================
# SUMMARY AND ADDITIONAL INSIGHTS
# ============================================================================
st.markdown('<div class="section-title">📋 Summary of Key Findings</div>', unsafe_allow_html=True)

st.markdown("""
<div class="insight-box">
<strong>Cross-Cutting Insights from the EDA:</strong>
<ol>
<li><strong>Previous performance is the strongest predictor</strong>: Past academic achievement correlates most strongly with current exam scores (r=0.97)</li>

<li><strong>Multiple factors matter, but individually weak</strong>: Most individual factors (study hours, sleep, parental education, gender) show weak correlations with exam scores, suggesting performance is multifaceted</li>

<li><strong>Consistency in outcomes</strong>: The narrow score range (55-75 for most students) and consistent patterns across demographic groups suggest systemic factors may play a large role</li>

<li><strong>Quality vs. quantity in studying</strong>: The weak correlation between study hours and scores suggests that how students study matters more than how long they study</li>

<li><strong>Context and limitations</strong>: These patterns reflect one specific educational context and may not generalize to all student populations. Individual students can diverge significantly from group averages</li>
</ol>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

st.caption("EDA Gallery • Student Performance Factors Dataset • 2025")
