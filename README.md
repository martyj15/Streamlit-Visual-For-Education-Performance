# Student Performance Analytics Portfolio

A multi-page Streamlit application that serves as both a professional portfolio and an analytics product showcasing data exploration, visualization, and dashboard development skills.

## 📊 About This Project

This portfolio analyzes the **Student Performance Factors** dataset (6,607 student records) to explore factors influencing academic outcomes. The application demonstrates:

- Exploratory Data Analysis (EDA) with diverse chart types
- Interactive dashboard with filters and real-time updates
- Professional bio and visualization philosophy
- Planned enhancements and project reflections

## 🚀 Quick Start

### Prerequisites

- Python 3.12+ 
- pip or uv package manager

### Installation

1. Clone this repository:
```bash
git clone https://github.com/yourusername/streamlit_portfolio_analytics_showcase.git
cd streamlit_portfolio_analytics_showcase
```

2. Create a virtual environment and install dependencies:
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

3. Run the application:
```bash
streamlit run app.py
```

4. Open your browser to `http://localhost:8501`

## 📁 Project Structure

```
streamlit_portfolio_analytics_showcase/
├── app.py                          # Home page
├── pages/
│   ├── 1_📄_Bio.py                # Professional bio and background
│   ├── 2_📊_Charts_Gallery.py     # EDA with 6+ chart types
│   ├── 3_📈_Dashboard.py          # Interactive dashboard
│   └── 4_🧭_Future_Work.py        # Planned enhancements
├── data/
│   └── StudentPerformanceFactors.csv  # Dataset (6,607 records)
├── assets/                        # Images and logos (optional)
├── requirements.txt               # Python dependencies
└── README.md                      # This file
```

## 🎯 Features

### Bio Page
- Professional summary and background
- Technical skills and experience highlights
- Visualization philosophy: Clarity, Accessibility, Ethics

### EDA Gallery
- **6 Different Chart Types**:
  1. Histogram (Score distribution)
  2. Scatter plot (Study hours vs. performance)
  3. Box plot (Attendance by school type)
  4. Bar chart (Parental education impact)
  5. Heatmap (Correlation matrix)
  6. Grouped bar chart (Multiple factors)
- "How to Read This Chart" guides for each visualization
- Detailed observations and insights
- Ethics note on working with student data

### Interactive Dashboard
- **5 Interactive Filters**:
  1. Exam score range slider
  2. School type selector
  3. Parental involvement multiselect
  4. Attendance range slider
  5. Motivation level multiselect
- **4 KPIs**: Average score, attendance, study hours, high performers
- **8+ Interactive Charts**: Distribution, demographics, performance analysis
- Real-time updates as filters change
- Data table export

### Future Work
- 6 concrete enhancement proposals
- Development reflections and learnings
- Technical challenges and solutions
- Skills demonstrated

## 📊 Dataset

**Source**: Student Performance Factors  
**Records**: 6,607 students  
**Features**: 20 variables including:
- Academic: Exam scores, previous scores, hours studied
- Behavioral: Attendance, sleep hours, physical activity
- Socioeconomic: Family income, parental education, internet access
- Environmental: School type, teacher quality, peer influence

## 🎨 Design Principles

- **Color-blind safe palettes**: Tested with deuteranopia and protanopia simulators
- **Sufficient contrast**: WCAG AA compliant text and background colors
- **Clear labels**: All axes, legends, and chart elements clearly labeled
- **Plain language**: Explanations written for non-technical audiences
- **Ethical data presentation**: Acknowledgment of limitations and biases

## 🛠️ Technologies Used

- **Streamlit** (1.51.0): Web application framework
- **Pandas** (2.3.3): Data manipulation and analysis
- **Plotly** (6.4.0): Interactive visualizations
- **Matplotlib** (3.10.7): Static visualizations
- **Seaborn** (0.13.2): Statistical visualizations
- **NumPy** (2.3.5): Numerical computing

## 📈 Key Insights

From the analysis:
1. **Previous performance is the strongest predictor** of current exam scores (r=0.97)
2. **Multiple factors matter**, but individually show weak correlations
3. **Study hours alone don't guarantee success** - quality matters more than quantity
4. **Minimal gender differences** in performance across all factors
5. **Attendance shows clearer impact** than most other behavioral variables

## 🔒 Ethics & Privacy

This dataset contains information about real students. All visualizations:
- Acknowledge data limitations and potential biases
- Avoid making causal claims from correlational data
- Present patterns for analysis, not judgments
- Include ethics notes about responsible interpretation

## 🚀 Future Enhancements

Planned next steps:
1. **Advanced Predictive Analytics**: ML models for score prediction
2. **Accessibility Audit**: WCAG 2.1 AA compliance improvements
3. **Real-Time Data Integration**: Live database connections
4. **Export & Reporting**: PDF reports and chart downloads
5. **Multi-Dataset Comparison**: Cross-school/district analysis
6. **A/B Testing**: User research on visualization effectiveness

## 👤 Author

**Martin Jimenez**  
Computer Science Senior | Metropolitan State University of Denver

- Professional barber (4 years) transitioning to product management
- Founding President, SHPE MSU Denver Chapter
- Product Designer & Front-End Lead at BREADCRUMBS

**Skills**: Python, JavaScript, React, Data Analysis, Product Management, Bilingual (English/Spanish)

**Contact**:
- LinkedIn: www.linkedin.com/in/mjimenez15
- GitHub: martyj15
- Email: Available upon request

## 📄 License

This project is available for educational and portfolio purposes. The dataset used is publicly available.

##  Acknowledgments

- Dataset: Student Performance Factors
- Framework: Streamlit community and documentation
- Inspiration: SVPG product management principles and UDL accessibility guidelines
- AI Assistance: AI was used throughout this project
---

**Built with Streamlit • Data Analysis Portfolio • 2025**
