# Employee Attrition Analysis – Python

## Project Overview

This project focuses on analysing employee attrition using Python. The objective is to identify patterns and factors associated with employees leaving an organisation and understand which employee groups have higher attrition rates.

The analysis uses the IBM HR Analytics Employee Attrition dataset, containing 1,470 employee records and 35 original columns.

## Objectives

- Understand the overall employee attrition rate.
- Analyse attrition across different employee categories.
- Identify patterns related to age, income, job satisfaction, overtime and work experience.
- Explore relationships between numerical variables and employee attrition.
- Prepare an enriched dataset for further analysis and dashboard development.

## Tools and Technologies

- **Python** – Data analysis
- **Pandas** – Data manipulation and analysis
- **NumPy** – Numerical operations
- **Matplotlib** – Data visualisation
- **Seaborn** – Statistical visualisation
- **OpenPyXL** – Excel file export
- **VS Code** – Development environment

## Project Workflow

### 1. Data Loading and Inspection
- Imported the dataset using Pandas.
- Examined the first few records, dataset dimensions and column names.
- Checked data types and statistical summaries.

### 2. Data Quality Checks
- Checked for missing values.
- Checked for duplicate records.
- Verified the dataset before performing further analysis.

### 3. Exploratory Data Analysis (EDA)
Analysed employee attrition across:
- Department and gender
- Age groups
- Marital status
- Job roles and job levels
- Overtime
- Business travel
- Education field
- Monthly income groups
- Years at company
- Job satisfaction and work-life balance
- Distance from home

### 4. Correlation Analysis
- Created a correlation matrix.
- Visualised correlations using a heatmap.
- Examined the relationship between numerical variables and the attrition indicator.

### 5. Data Visualisation
Created charts to understand employee attrition patterns and compare different employee groups.

### 6. Data Export
- Created additional analysis columns such as AgeGroup, IncomeGroup, ExperienceGroup, DistanceGroup and AttritionFlag.
- Exported the enriched dataset as a CSV file.
- Exported analysis results into an Excel workbook.

## Key Findings

| Analysis | Finding |
|---|---:|
| Overall attrition rate | 16.12% |
| Attrition among employees working overtime | 30.53% |
| Attrition among employees aged 18–25 | 35.77% |
| Attrition among Sales Representatives | 39.76% |
| Attrition among employees with 0–1 years at the company | 34.88% |
| Attrition among single employees | 25.53% |

### Additional Insights

- Employees who left had a lower average monthly income than employees who stayed.
- Employees who left had fewer average years at the company.
- Employees who left had lower average job satisfaction.
- Total working years and job level showed negative correlations with the attrition indicator.

*Note: These findings describe associations in the dataset and do not establish causation.*

## Project Structure

```text
Python/
│
├── main.py
├── WA_Fn-UseC_-HR-Employee-Attrition.csv
├── Employee_Attrition_Python_Analysis.xlsx
├── outputs/
│   ├── final_employee_data.csv
│   └── Analysis results and screenshots
└── README.md
```

## Output Files

- **Employee_Attrition_Python_Analysis.xlsx** – Excel workbook containing exported analysis results.
- **final_employee_data.csv** – Enriched dataset containing 1,470 records and 40 columns.
- **outputs/** – Generated analysis results and visualisation screenshots.

## Conclusion

The Python analysis identified several employee groups with comparatively higher attrition rates, particularly employees working overtime, younger employees and employees in certain job roles.

The enriched dataset and analysis outputs can be used for further dashboard development and business reporting in Power BI.

## Dataset

IBM HR Analytics Employee Attrition & Performance dataset.

**Project Status:** Python Analysis Completed