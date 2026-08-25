# Automated CRM Data Cleaning & Reporting Engine

### Executive Summary
This enterprise tool automates the ingestion, preprocessing, and reporting of raw CRM marketing and web design agency datasets. It eliminates manual data hygiene bottlenecks by programmatically handling missing values, standardizing formats, and removing duplicates.

### Key Features & Workflow
*   **Automated Auditing:** Instantly scans uploaded CSV/Excel files to quantify missing fields and duplicate entries.
*   **Data Preprocessing Pipeline:**
    *   Drops duplicate client records to ensure data integrity.
    *   Standardizes text columns (strips whitespace and applies Title Case).
    *   Imputes missing categorical data with `'Unknown'` and numerical budgets using median values.
*   **Automated Reporting:** Generates dynamic visual summaries (Service distribution and Budget analytics) using Plotly.
*   **Export Utility:** Allows users to download a clean, pristine version of the processed dataset with a single click.

### Tech Stack
*   Python 3.x
*   Streamlit (Interactive UI)
*   Pandas & NumPy (Data Cleaning & Transformation)
*   Plotly (Visualizations)