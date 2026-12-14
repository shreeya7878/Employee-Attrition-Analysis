# 📊 Employee Attrition Analysis

### Turning HR Data into Actionable Business Insights

An end-to-end data analytics project exploring employee attrition patterns using **Excel, SQL, Python, and Power BI**. The objective is to understand workforce trends, identify factors associated with employee turnover, and provide data-driven recommendations for improving employee retention.

![Python](https://img.shields.io/badge/Python-Data%20Analysis-blue?logo=python)
![SQL](https://img.shields.io/badge/SQL-Data%20Analysis-orange?logo=mysql)
![Excel](https://img.shields.io/badge/Excel-Analysis-green?logo=microsoftexcel)
![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-yellow?logo=powerbi)

---

## 📌 Project at a Glance

| Metric | Result |
|:---|---:|
| Total Employee Records | **1,470** |
| Employees Who Left | **237** |
| Overall Attrition Rate | **16.12%** |
| Original Dataset Columns | **35** |
| Missing Values | **0** |
| Duplicate Records | **0** |

---

## 🎯 Business Problem

Employee attrition can increase recruitment costs, disrupt business operations, and affect organizational performance.

The goal of this project is to analyze employee data and answer important business questions:

- Which departments and job roles experience higher attrition?
- Does overtime have an association with employee turnover?
- Which age groups are more likely to leave?
- How do income, job satisfaction, and experience relate to attrition?
- What actions can organizations take to improve employee retention?

## 🎯 Project Objectives

- Clean and prepare employee data for analysis.
- Perform exploratory data analysis (EDA).
- Identify attrition trends across departments, job roles, and demographics.
- Analyze factors associated with employee turnover.
- Create meaningful visualizations and business insights.
- Develop recommendations to support HR decision-making.

## 🛠️ Tools & Technologies

| Tool | Application |
|---|---|
| Python | Data cleaning, EDA and analysis |
| Pandas & NumPy | Data manipulation and numerical analysis |
| Matplotlib & Seaborn | Data visualization |
| SQL (MySQL) | Data querying and analysis |
| Microsoft Excel | Data preparation, Pivot Tables and analysis |
| Power BI | Dashboard development (in progress) |
| Git & GitHub | Version control and project documentation |

## 🔄 Project Workflow

1. **Data Understanding:** Examined the IBM HR Analytics dataset and its structure.
2. **Data Cleaning:** Checked missing values, duplicate records and data consistency.
3. **Excel Analysis:** Explored department, job role, overtime and distance-from-home trends.
4. **SQL Analysis:** Used queries, aggregations and grouping to investigate attrition patterns.
5. **Python Analysis:** Performed EDA, statistical comparisons, correlation analysis and visualizations.
6. **Power BI:** Dashboard development is currently in progress.

## 📈 Key Findings

| Area | Finding |
|---|---|
| Overall Attrition | 16.12% |
| Overtime | Employees working overtime had a 30.53% attrition rate |
| Age Group | Employees aged 18–25 had the highest age-group attrition rate at 35.77% |
| Job Role | Sales Representatives had the highest job-role attrition rate at 39.76% |
| Tenure | Employees with 0–1 years at the company had a 34.88% attrition rate |
| Marital Status | Single employees had a 25.53% attrition rate |

*These findings describe associations in the dataset and do not establish causation.*

---

## 📊 Visual Analysis & Insights

The following visualizations highlight important patterns identified during exploratory data analysis.

### 1. Attrition Across Age Groups

![Employee Attrition by Age Group](Python/outputs/charts/Figure_20.png)

### 2. Attrition Rate by Job Role

![Attrition Rate by Job Role](Python/outputs/charts/Figure_34.png)

### 3. Monthly Income Distribution

![Monthly Income Distribution](Python/outputs/charts/Figure_30.png)

### 4. Years at Company vs Attrition

![Years at Company vs Attrition](Python/outputs/charts/Figure_36.png)

### 5. Correlation Heatmap

![Employee Correlation Heatmap](Python/outputs/charts/Figure_2.png)

### 6. Factors Associated with Employee Attrition

![Factors Associated with Attrition](Python/outputs/charts/Figure_41.png)

---

## 💡 Business Recommendations

Based on the analysis, organizations could consider:

- Reviewing overtime policies and employee workloads.
- Strengthening onboarding and support for new employees.
- Investigating retention challenges in high-attrition job roles.
- Reviewing employee compensation and career development opportunities.
- Conducting regular employee satisfaction and engagement surveys.

---

## 📂 Project Structure

```text
Employee-Attrition-Analysis/
│
├── Dataset/
│   └── README.md
│
├── Excel/
│   ├── Employee_Attrition_Analysis.xlsx
│   ├── Employee_Attrition_Cleaned_Data.xlsx
│   └── README.md
│
├── SQL/
│   ├── employee_attrition_analysis.sql
│   └── README.md
│
├── Python/
│   ├── main.py
│   ├── requirements.txt
│   ├── README.md
│   ├── WA_Fn-UseC_-HR-Employee-Attrition.csv
│   └── outputs/
│       ├── final_employee_data.csv
│       ├── Employee_Attrition_Python_Analysis.xlsx
│       └── charts/
│           ├── Figure_2.png
│           ├── Figure_20.png
│           ├── Figure_22.png
│           ├── Figure_30.png
│           ├── Figure_31.png
│           ├── Figure_34.png
│           ├── Figure_36.png
│           ├── Figure_39.png
│           └── Figure_41.png
│
├── Power BI/
│   └── README.md
│
├── Screenshots/
│   └── README.md
│
├── .gitignore
└── README.md
```

## 📊 Project Sections

- [Excel Analysis](Excel/)
- [SQL Analysis](SQL/)
- [Python Analysis](Python/)
- [Power BI Dashboard](Power%20BI/)
- [Project Screenshots](Screenshots/)

## ⚙️ How to Run the Python Analysis

1. Clone this repository:

   ```bash
   git clone https://github.com/shreeya7878/Employee-Attrition-Analysis.git
   ```

2. Navigate to the Python folder:

   ```bash
   cd Employee-Attrition-Analysis/Python
   ```

3. Install the required libraries:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the analysis:

   ```bash
   python main.py
   ```

## 📁 Dataset

The project uses the IBM HR Analytics Employee Attrition dataset. Refer to the Dataset folder for dataset details and source attribution.

## 🚀 Project Status

- [x] Excel Analysis
- [x] SQL Analysis
- [x] Python Analysis
- [ ] Power BI Dashboard
- [ ] Final Project Documentation

---

## 👩‍💻 Author

**Shreeya Gupta**

Data Analytics | Python | SQL | Excel | Power BI

[GitHub Profile](https://github.com/shreeya7878)

---

*This project was developed to apply data analytics techniques to a real-world HR business problem and translate analytical findings into actionable insights.*
