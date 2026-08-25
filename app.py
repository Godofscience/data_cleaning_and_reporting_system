import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import io

# 1. Enterprise UI Configuration
st.set_page_config(page_title="Data Cleaning Automation Engine", layout="wide")

custom_css = """
<style>
    .stApp { background-color: #F8FAFC; color: #0F172A; font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; }
    h1, h2, h3 { color: #1E293B !important; }
    .metric-card {
        background-color: #FFFFFF; border: 1px solid #E2E8F0; padding: 20px; border-radius: 8px;
        box-shadow: 0 1px 3px rgba(0,0,0,0.05); text-align: center;
    }
    .metric-value { font-size: 24px; font-weight: bold; color: #0284C7; }
    .exec-summary { background-color: #F0FDF4; border-left: 5px solid #16A34A; padding: 15px; border-radius: 4px; margin-bottom: 20px; }
    .audit-trail { background-color: #FFFBEB; border-left: 5px solid #F59E0B; padding: 15px; border-radius: 4px; margin-bottom: 20px; }
</style>
"""
st.markdown(custom_css, unsafe_allow_html=True)

st.title("⚙️ Automated CRM Data Cleaning & Reporting")
st.markdown("""
<div class="exec-summary">
    <strong>Workflow Automation:</strong> Upload raw, inconsistent CRM exports. This engine automatically identifies and handles missing values, removes duplicates, standardizes text formatting, and generates an actionable reporting summary.
</div>
""", unsafe_allow_html=True)

# 2. File Upload Module
uploaded_file = st.file_uploader("Upload Raw Client CRM Data (CSV format)", type=['csv'])

if uploaded_file is not None:
    # A. Ingest Raw Data
    df_raw = pd.read_csv(uploaded_file)
    initial_rows, initial_cols = df_raw.shape
    initial_duplicates = df_raw.duplicated().sum()
    initial_missing = df_raw.isna().sum().sum()
    
    st.write("---")
    st.subheader("1. Data Health Audit (Before Automation)")
    
    col1, col2, col3 = st.columns(3)
    col1.markdown(f"<div class='metric-card'>Total Records Uploaded<br><span class='metric-value'>{initial_rows}</span></div>", unsafe_allow_html=True)
    col2.markdown(f"<div class='metric-card'>Duplicate Rows Detected<br><span class='metric-value' style='color:#EF4444;'>{initial_duplicates}</span></div>", unsafe_allow_html=True)
    col3.markdown(f"<div class='metric-card'>Missing Values Detected<br><span class='metric-value' style='color:#EF4444;'>{initial_missing}</span></div>", unsafe_allow_html=True)

    with st.expander("View Raw Data Snippet"):
        st.dataframe(df_raw.head(10), use_container_width=True)

    # B. Execution: The Cleaning Algorithm
    df_clean = df_raw.copy()
    
    # 1. Remove Duplicates
    df_clean = df_clean.drop_duplicates()
    
    # 2. Standardize Inconsistent Text (Strip whitespace and convert to Title Case)
    text_cols = df_clean.select_dtypes(include=['object']).columns
    for col in text_cols:
        df_clean[col] = df_clean[col].astype(str).str.strip().str.title()
        # Fix the NaN string conversion issue caused by pandas astype(str)
        df_clean[col] = df_clean[col].replace('Nan', np.nan)
        
    # 3. Handle Missing Values
    # Fill categorical missing values with 'Unknown'
    for col in text_cols:
        df_clean[col] = df_clean[col].fillna('Unknown')
        
    # Fill numerical missing values with the Median
    num_cols = df_clean.select_dtypes(include=['number']).columns
    for col in num_cols:
        median_val = df_clean[col].median()
        df_clean[col] = df_clean[col].fillna(median_val)

    # Calculate after-cleaning stats
    final_rows = len(df_clean)
    rows_dropped = initial_rows - final_rows
    
    st.write("---")
    st.subheader("2. Processing Execution Log")
    st.markdown(f"""
    <div class="audit-trail">
        <strong>Audit Trail:</strong><br>
        ✅ Removed {rows_dropped} duplicate client records.<br>
        ✅ Standardized text formatting (stripped leading/trailing whitespaces and applied Title Case) across all string columns.<br>
        ✅ Imputed {initial_missing} missing values (Median strategy used for Budgets, 'Unknown' label applied to Categorical fields).
    </div>
    """, unsafe_allow_html=True)

    # C. Reporting Summary
    st.subheader("3. Automated Visual Summary")
    
    col_chart1, col_chart2 = st.columns(2)
    with col_chart1:
        # Service Distribution Chart
        service_counts = df_clean['Service_Type'].value_counts().reset_index()
        service_counts.columns = ['Service_Type', 'Count']
        fig_bar = px.bar(service_counts, x='Count', y='Service_Type', orientation='h', 
                         title='Client Distribution by Service', color='Count', color_continuous_scale='Blues')
        fig_bar.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", yaxis={'categoryorder':'total ascending'})
        st.plotly_chart(fig_bar, use_container_width=True)

    with col_chart2:
        # Budget Distribution Chart
        fig_box = px.box(df_clean, x='Lead_Source', y='Project_Budget_USD', 
                         title='Budget Distribution by Lead Source', color_discrete_sequence=['#16A34A'])
        fig_box.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(fig_box, use_container_width=True)

    # D. Output Export
    st.subheader("4. Final Processed Dataset")
    st.dataframe(df_clean.head(15), use_container_width=True)
    
    # Generate CSV download buffer
    csv_buffer = io.StringIO()
    df_clean.to_csv(csv_buffer, index=False)
    
    st.download_button(
        label="📥 Download Cleaned & Formatted Dataset",
        data=csv_buffer.getvalue(),
        file_name="Cleaned_Agency_CRM_Data.csv",
        mime="text/csv",
        use_container_width=True
    )
else:
    st.info("⬆️ Please upload a CSV file to initiate the automated cleaning process.")