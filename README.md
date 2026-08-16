# Data Insights Dashboard

An interactive data analytics dashboard built with Python, pandas, and Streamlit. Users can upload CSV datasets and quickly explore their structure, quality, statistical properties, distributions, and relationships through automated analysis and interactive visualisations.

## Features

- Upload and analyse CSV datasets
- Preview uploaded data
- Automatically detect numerical and categorical columns
- View dataset size, missing values, and duplicate records
- Generate descriptive statistics
- Explore numerical distributions with histograms
- Analyse categorical distributions
- Compare numerical variables using scatter plots
- Generate a correlation matrix
- Automatically identify the strongest correlation
- Generate key data-quality and statistical insights
- Handle different CSV encodings and common file errors

## Technologies Used

- **Python** — core application logic
- **pandas** — data loading, cleaning, analysis, and statistics
- **Streamlit** — interactive web interface and data visualisations

## Project Structure

```text
data-insights-dashboard/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
└── screenshots/
    ├── interface.png
    ├── preview.png
    ├── summary-statistics.png
    ├── histogram.png
    ├── scatterplot.png
    └── correlation-analysis.png
```

## How It Works

1. The user uploads a CSV dataset.
2. pandas reads and processes the file.
3. The dashboard removes automatically generated unnamed columns and identifies numerical and categorical data.
4. Dataset quality is assessed through missing-value and duplicate checks.
5. Descriptive statistics are calculated for numerical variables.
6. Interactive visualisations allow users to explore distributions and relationships.
7. Correlation analysis identifies relationships between numerical variables.
8. The dashboard automatically highlights key findings from the analysis.

## Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/data-insights-dashboard.git
cd data-insights-dashboard
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

**Windows:**

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
streamlit run app.py
```

The application will open in your web browser. Upload a CSV file to begin exploring the dataset.

## Screenshots

### Dashboard Interface

![Dashboard Interface](screenshots/interface.png)

### Dataset Preview and Key Insights

![Dataset Preview](screenshots/preview.png)

### Summary Statistics

![Summary Statistics](screenshots/summary-statistics.png)

### Numerical Distribution

![Histogram](screenshots/histogram.png)

### Variable Relationship

![Scatter Plot](screenshots/scatterplot.png)

### Correlation Analysis

![Correlation Analysis](screenshots/correlation-analysis.png)

## What I Learned

Building this project provided practical experience with:

- Loading and processing CSV data with pandas
- Cleaning datasets and handling missing or duplicate data
- Identifying numerical and categorical variables
- Performing exploratory data analysis (EDA)
- Calculating descriptive statistics and correlations
- Building interactive data visualisations
- Handling encoding and malformed-file errors
- Designing a clean Streamlit dashboard for data exploration

## Future Improvements

Possible extensions include:

- More chart types and custom visualisation controls
- Date-based trend analysis
- Automatic outlier detection
- Downloadable cleaned datasets
- Filtering datasets directly within the dashboard
- Support for Excel files
- More advanced statistical analysis
- Deployment as a publicly accessible web application

## Status

Functional prototype complete.

