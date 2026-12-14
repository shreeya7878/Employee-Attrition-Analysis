import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("WA_Fn-UseC_-HR-Employee-Attrition.csv")
print(df.head())

print("Dataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nDataset Information:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())

print("\nStatistical Summary:")
print(df.describe())

print("\nOverall Employee Attrition:")
print(df['Attrition'].value_counts())

print("\nOverall Attrition Percentage:")

attrition_percentage = df['Attrition'].value_counts(normalize=True) * 100

print(attrition_percentage)

print("\nAttrition by Department:")

department_attrition = df.groupby('Department')['Attrition'].value_counts()

print(department_attrition)


print("\nDepartment-wise Attrition Rate:")

department_rate = df.groupby('Department').apply(
    lambda x: (x['Attrition'] == 'Yes').mean() * 100
)

print(department_rate.round(2))

print("\nAttrition by Gender:")

gender_attrition = df.groupby('Gender')['Attrition'].value_counts()

print(gender_attrition)

print("\nGender-wise Attrition Rate:")

gender_rate = df.groupby('Gender').apply(
    lambda x: (x['Attrition'] == 'Yes').mean() * 100
)

print(gender_rate.round(2))

print("\nAttrition by Overtime:")

overtime_attrition = df.groupby('OverTime')['Attrition'].value_counts()

print(overtime_attrition)

print("\nOvertime-wise Attrition Rate:")

overtime_rate = df.groupby('OverTime').apply(
    lambda x: (x['Attrition'] == 'Yes').mean() * 100
)

print(overtime_rate.round(2))

print("\nAttrition by Marital Status:")

marital_attrition = df.groupby('MaritalStatus')['Attrition'].value_counts()

print(marital_attrition)


print("\nMarital Status-wise Attrition Rate:")

marital_rate = df.groupby('MaritalStatus').apply(
    lambda x: (x['Attrition'] == 'Yes').mean() * 100
)

print(marital_rate.round(2))


print("\nCreating Age Groups:")

df['AgeGroup'] = pd.cut(
    df['Age'],
    bins=[18, 25, 35, 45, 55, 65],
    labels=['18-25', '26-35', '36-45', '46-55', '56-65'],
    include_lowest=True
)

print(df['AgeGroup'].value_counts().sort_index())


print("\nAttrition by Age Group:")

age_attrition = df.groupby('AgeGroup', observed=True)['Attrition'].value_counts()

print(age_attrition)

print("\nAge Group-wise Attrition Rate:")

age_rate = df.groupby('AgeGroup', observed=True).apply(
    lambda x: (x['Attrition'] == 'Yes').mean() * 100
)

print(age_rate.round(2))

print("\nAttrition by Job Satisfaction:")

satisfaction_attrition = df.groupby('JobSatisfaction')['Attrition'].value_counts()

print(satisfaction_attrition)


print("\nJob Satisfaction-wise Attrition Rate:")

satisfaction_rate = df.groupby('JobSatisfaction').apply(
    lambda x: (x['Attrition'] == 'Yes').mean() * 100
)

print(satisfaction_rate.round(2))

print("\nAttrition by Job Role:")

jobrole_attrition = df.groupby('JobRole')['Attrition'].value_counts()

print(jobrole_attrition)

print("\nJob Role-wise Attrition Rate:")

jobrole_rate = df.groupby('JobRole').apply(
    lambda x: (x['Attrition'] == 'Yes').mean() * 100
)

print(jobrole_rate.round(2))


print("\nAttrition by Education Field:")

education_attrition = df.groupby('EducationField')['Attrition'].value_counts()

print(education_attrition)

print("\nEducation Field-wise Attrition Rate:")

education_rate = df.groupby('EducationField').apply(
    lambda x: (x['Attrition'] == 'Yes').mean() * 100
)

print(education_rate.round(2))

print("\nAttrition by Business Travel:")

travel_attrition = df.groupby('BusinessTravel')['Attrition'].value_counts()

print(travel_attrition)


print("\nBusiness Travel-wise Attrition Rate:")

travel_rate = df.groupby('BusinessTravel').apply(
    lambda x: (x['Attrition'] == 'Yes').mean() * 100
)

print(travel_rate.round(2))

print("\nAttrition by Job Level:")

joblevel_attrition = df.groupby('JobLevel')['Attrition'].value_counts()

print(joblevel_attrition)


print("\nJob Level-wise Attrition Rate:")

joblevel_rate = df.groupby('JobLevel').apply(
    lambda x: (x['Attrition'] == 'Yes').mean() * 100
)

print(joblevel_rate.round(2))

print("\nCreating Monthly Income Groups:")

df['IncomeGroup'] = pd.cut(
    df['MonthlyIncome'],
    bins=[0, 3000, 5000, 10000, 15000, 20000],
    labels=['0-3000', '3001-5000', '5001-10000', '10001-15000', '15001-20000']
)

print(df['IncomeGroup'].value_counts().sort_index())

print("\nAttrition by Income Group:")

income_attrition = df.groupby('IncomeGroup', observed=True)['Attrition'].value_counts()

print(income_attrition)

print("\nIncome Group-wise Attrition Rate:")

income_rate = df.groupby('IncomeGroup', observed=True).apply(
    lambda x: (x['Attrition'] == 'Yes').mean() * 100
)

print(income_rate.round(2))

print("\nCreating Years at Company Groups:")

df['ExperienceGroup'] = pd.cut(
    df['YearsAtCompany'],
    bins=[-1, 1, 5, 10, 15, 20, 40],
    labels=['0-1', '2-5', '6-10', '11-15', '16-20', '20+']
)

print(df['ExperienceGroup'].value_counts().sort_index())


print("\nAttrition by Experience Group:")

experience_attrition = df.groupby('ExperienceGroup', observed=True)['Attrition'].value_counts()

print(experience_attrition)

print("\nExperience Group-wise Attrition Rate:")

experience_rate = df.groupby('ExperienceGroup', observed=True).apply(
    lambda x: (x['Attrition'] == 'Yes').mean() * 100
)

print(experience_rate.round(2))

print("\nCreating Distance Groups:")

df['DistanceGroup'] = pd.cut(
    df['DistanceFromHome'],
    bins=[0, 5, 10, 15, 20, 30],
    labels=['0-5', '6-10', '11-15', '16-20', '21-30']
)

print(df['DistanceGroup'].value_counts().sort_index())

print("\nAttrition by Distance Group:")

distance_attrition = df.groupby('DistanceGroup', observed=True)['Attrition'].value_counts()

print(distance_attrition)


print("\nDistance Group-wise Attrition Rate:")

distance_rate = df.groupby('DistanceGroup', observed=True).apply(
    lambda x: (x['Attrition'] == 'Yes').mean() * 100
)

print(distance_rate.round(2))

print("\nAttrition by Years in Current Role:")

role_years_attrition = df.groupby('YearsInCurrentRole')['Attrition'].value_counts()

print(role_years_attrition)

print("\nYears in Current Role-wise Attrition Rate:")

role_years_rate = df.groupby('YearsInCurrentRole').apply(
    lambda x: (x['Attrition'] == 'Yes').mean() * 100
)

print(role_years_rate.round(2))


print("\nAttrition by Years Since Last Promotion:")

promotion_attrition = df.groupby('YearsSinceLastPromotion')['Attrition'].value_counts()

print(promotion_attrition)

print("\nYears Since Last Promotion-wise Attrition Rate:")

promotion_rate = df.groupby('YearsSinceLastPromotion').apply(
    lambda x: (x['Attrition'] == 'Yes').mean() * 100
)

print(promotion_rate.round(2))

print("\nAttrition by Years with Current Manager:")

manager_attrition = df.groupby('YearsWithCurrManager')['Attrition'].value_counts()

print(manager_attrition)

print("\nYears with Current Manager-wise Attrition Rate:")

manager_rate = df.groupby('YearsWithCurrManager').apply(
    lambda x: (x['Attrition'] == 'Yes').mean() * 100
)

print(manager_rate.round(2))

print("\nNumerical Columns:")

numerical_columns = df.select_dtypes(include=['int64', 'float64']).columns

print(numerical_columns)

print("\nCorrelation Matrix:")

correlation = df.select_dtypes(include=['number']).drop(
    columns=['EmployeeCount', 'EmployeeNumber', 'StandardHours']
).corr()

print(correlation.round(2))


print("\nCorrelation Heatmap:")

plt.figure(figsize=(16, 12))

sns.heatmap(
    correlation,
    annot=True,
    cmap='coolwarm',
    fmt='.2f'
)
plt.title('Correlation Heatmap - Employee Attrition Dataset')
plt.show()

print("\nOverall Employee Attrition Visualization:")

plt.figure(figsize=(7, 5))

sns.countplot(
    data=df,
    x='Attrition',
    hue='Attrition',
    palette='Set2',
    legend=False
)

plt.title('Overall Employee Attrition')
plt.xlabel('Attrition')
plt.ylabel('Number of Employees')

plt.show()

print("\nDepartment-wise Attrition Visualization:")

plt.figure(figsize=(9, 5))

sns.countplot(
    data=df,
    x='Department',
    hue='Attrition',
    palette='Set2'
)

plt.title('Employee Attrition by Department')
plt.xlabel('Department')
plt.ylabel('Number of Employees')
plt.xticks(rotation=10)
plt.legend(title='Attrition')

plt.show()

print("\nGender-wise Attrition Visualization:")

plt.figure(figsize=(7, 5))

sns.countplot(
    data=df,
    x='Gender',
    hue='Attrition',
    palette='Set2'
)

plt.title('Employee Attrition by Gender')
plt.xlabel('Gender')
plt.ylabel('Number of Employees')
plt.legend(title='Attrition')

plt.show()


print("\nOvertime-wise Attrition Visualization:")

plt.figure(figsize=(7, 5))

sns.countplot(
    data=df,
    x='OverTime',
    hue='Attrition',
    palette='Set2'
)

plt.title('Employee Attrition by Overtime')
plt.xlabel('Overtime')
plt.ylabel('Number of Employees')
plt.legend(title='Attrition')

plt.show()


print("\nMarital Status-wise Attrition Visualization:")

plt.figure(figsize=(8, 5))

sns.countplot(
    data=df,
    x='MaritalStatus',
    hue='Attrition',
    palette='Set2'
)

plt.title('Employee Attrition by Marital Status')
plt.xlabel('Marital Status')
plt.ylabel('Number of Employees')
plt.legend(title='Attrition')

plt.show()


print("\nAge-wise Attrition Visualization:")

plt.figure(figsize=(9, 5))

sns.countplot(
    data=df,
    x='AgeGroup',
    hue='Attrition',
    palette='Set2'
)

plt.title('Employee Attrition by Age Group')
plt.xlabel('Age Group')
plt.ylabel('Number of Employees')
plt.legend(title='Attrition')

plt.show()

print("\nJob Satisfaction-wise Attrition Visualization:")

plt.figure(figsize=(8, 5))

sns.countplot(
    data=df,
    x='JobSatisfaction',
    hue='Attrition',
    palette='Set2'
)

plt.title('Employee Attrition by Job Satisfaction')
plt.xlabel('Job Satisfaction Level')
plt.ylabel('Number of Employees')
plt.legend(title='Attrition')

plt.show()

print("\nJob Role-wise Attrition Visualization:")

plt.figure(figsize=(12, 6))

sns.countplot(
    data=df,
    y='JobRole',
    hue='Attrition',
    palette='Set2'
)

plt.title('Employee Attrition by Job Role')
plt.xlabel('Number of Employees')
plt.ylabel('Job Role')
plt.legend(title='Attrition')

plt.tight_layout()
plt.show()


print("\nEducation Field-wise Attrition Visualization:")

plt.figure(figsize=(10, 5))

sns.countplot(
    data=df,
    x='EducationField',
    hue='Attrition',
    palette='Set2'
)

plt.title('Employee Attrition by Education Field')
plt.xlabel('Education Field')
plt.ylabel('Number of Employees')
plt.xticks(rotation=15)
plt.legend(title='Attrition')

plt.tight_layout()
plt.show()

print("\nBusiness Travel-wise Attrition Visualization:")

plt.figure(figsize=(9, 5))

sns.countplot(
    data=df,
    x='BusinessTravel',
    hue='Attrition',
    palette='Set2'
)

plt.title('Employee Attrition by Business Travel')
plt.xlabel('Business Travel')
plt.ylabel('Number of Employees')
plt.xticks(rotation=10)
plt.legend(title='Attrition')

plt.tight_layout()
plt.show()

print("\nJob Level-wise Attrition Visualization:")

plt.figure(figsize=(8, 5))

sns.countplot(
    data=df,
    x='JobLevel',
    hue='Attrition',
    palette='Set2'
)

plt.title('Employee Attrition by Job Level')
plt.xlabel('Job Level')
plt.ylabel('Number of Employees')
plt.legend(title='Attrition')

plt.show()

plt.close('all')

print("\nIncome Group-wise Attrition Visualization:")

plt.figure(figsize=(10, 5))

sns.countplot(
    data=df,
    x='IncomeGroup',
    hue='Attrition',
    palette='Set2'
)

plt.title('Employee Attrition by Monthly Income Group')
plt.xlabel('Monthly Income Group')
plt.ylabel('Number of Employees')
plt.xticks(rotation=15)
plt.legend(title='Attrition')

plt.tight_layout()
plt.show()


plt.close('all')

print("\nExperience Group-wise Attrition Visualization:")

plt.figure(figsize=(10, 5))

sns.countplot(
    data=df,
    x='ExperienceGroup',
    hue='Attrition',
    palette='Set2'
)

plt.title('Employee Attrition by Years at Company')
plt.xlabel('Years at Company')
plt.ylabel('Number of Employees')
plt.legend(title='Attrition')

plt.tight_layout()
plt.show()

plt.close('all')

print("\nDepartment-wise Attrition Rate Visualization:")

department_rate = df.groupby('Department').apply(
    lambda x: (x['Attrition'] == 'Yes').mean() * 100
)

plt.figure(figsize=(8, 5))

sns.barplot(
    x=department_rate.index,
    y=department_rate.values
)

plt.title('Department-wise Employee Attrition Rate')
plt.xlabel('Department')
plt.ylabel('Attrition Rate (%)')

plt.ylim(0, 25)

plt.show()


plt.close('all')

print("\nMonthly Income vs Attrition:")

plt.figure(figsize=(8, 5))

sns.boxplot(
    data=df,
    x='Attrition',
    y='MonthlyIncome',
    hue='Attrition',
    palette='Set2',
    legend=False
)

plt.title('Monthly Income Distribution by Attrition')
plt.xlabel('Attrition')
plt.ylabel('Monthly Income')

plt.show()


plt.close('all')

plt.figure(figsize=(8, 5))

sns.histplot(
    data=df,
    x='Age',
    bins=20,
    kde=True
)

plt.title('Employee Age Distribution')
plt.xlabel('Age')
plt.ylabel('Number of Employees')

plt.show()

plt.close('all')

plt.figure(figsize=(8, 5))

sns.boxplot(
    data=df,
    x='Attrition',
    y='YearsAtCompany',
    hue='Attrition',
    palette='Set2',
    legend=False
)

plt.title('Years at Company vs Attrition')
plt.xlabel('Attrition')
plt.ylabel('Years at Company')

plt.show()

plt.close('all')

overtime_attrition = df.groupby('OverTime', observed=True)['Attrition'].apply(
    lambda x: (x == 'Yes').mean() * 100
)

plt.figure(figsize=(8, 5))

sns.barplot(
    x=overtime_attrition.index,
    y=overtime_attrition.values,
    hue=overtime_attrition.index,
    palette='Set2',
    legend=False
)

plt.title('Attrition Rate by Overtime')
plt.xlabel('Overtime')
plt.ylabel('Attrition Rate (%)')

plt.show()

plt.close('all')

job_role_attrition = df.groupby('JobRole', observed=True)['Attrition'].apply(
    lambda x: (x == 'Yes').mean() * 100
).sort_values(ascending=False)

plt.figure(figsize=(11, 6))

sns.barplot(
    x=job_role_attrition.values,
    y=job_role_attrition.index,
    hue=job_role_attrition.index,
    palette='viridis',
    legend=False
)

plt.title('Attrition Rate by Job Role')
plt.xlabel('Attrition Rate (%)')
plt.ylabel('Job Role')

plt.show()

plt.close('all')

age_attrition = df.groupby('AgeGroup', observed=True)['Attrition'].apply(
    lambda x: (x == 'Yes').mean() * 100
)

plt.figure(figsize=(9, 5))

sns.barplot(
    x=age_attrition.index,
    y=age_attrition.values,
    hue=age_attrition.index,
    palette='Set2',
    legend=False
)

plt.title('Attrition Rate by Age Group')
plt.xlabel('Age Group')
plt.ylabel('Attrition Rate (%)')

plt.show()


plt.close('all')

income_attrition = df.groupby('IncomeGroup', observed=True)['Attrition'].apply(
    lambda x: (x == 'Yes').mean() * 100
)

plt.figure(figsize=(10, 5))

sns.barplot(
    x=income_attrition.index,
    y=income_attrition.values,
    hue=income_attrition.index,
    palette='Set2',
    legend=False
)

plt.title('Attrition Rate by Monthly Income Group')
plt.xlabel('Monthly Income Group')
plt.ylabel('Attrition Rate (%)')

plt.show()


plt.close('all')

experience_attrition = df.groupby('ExperienceGroup', observed=True)['Attrition'].apply(
    lambda x: (x == 'Yes').mean() * 100
)

plt.figure(figsize=(9, 5))

sns.barplot(
    x=experience_attrition.index,
    y=experience_attrition.values,
    hue=experience_attrition.index,
    palette='Set2',
    legend=False
)

plt.title('Attrition Rate by Years at Company')
plt.xlabel('Years at Company')
plt.ylabel('Attrition Rate (%)')

plt.show()


plt.close('all')

distance_attrition = df.groupby('DistanceGroup', observed=True)['Attrition'].apply(
    lambda x: (x == 'Yes').mean() * 100
)

plt.figure(figsize=(9, 5))

sns.barplot(
    x=distance_attrition.index,
    y=distance_attrition.values,
    hue=distance_attrition.index,
    palette='Set2',
    legend=False
)

plt.title('Attrition Rate by Distance from Home')
plt.xlabel('Distance from Home (Miles)')
plt.ylabel('Attrition Rate (%)')

plt.show()

plt.close('all')

promotion_attrition = df.groupby('YearsSinceLastPromotion')['Attrition'].apply(
    lambda x: (x == 'Yes').mean() * 100
)

plt.figure(figsize=(10, 5))

sns.barplot(
    x=promotion_attrition.index,
    y=promotion_attrition.values,
    color='steelblue'
)

plt.title('Attrition Rate by Years Since Last Promotion')
plt.xlabel('Years Since Last Promotion')
plt.ylabel('Attrition Rate (%)')

plt.show()

plt.close('all')

manager_attrition = df.groupby('YearsWithCurrManager')['Attrition'].apply(
    lambda x: (x == 'Yes').mean() * 100
)

plt.figure(figsize=(10, 5))

sns.barplot(
    x=manager_attrition.index,
    y=manager_attrition.values,
    color='steelblue'
)

plt.title('Attrition Rate by Years with Current Manager')
plt.xlabel('Years with Current Manager')
plt.ylabel('Attrition Rate (%)')

plt.show()

plt.close('all')

df['AttritionFlag'] = df['Attrition'].map({
    'Yes': 1,
    'No': 0
})

attrition_corr = df.select_dtypes(include='number').corr()['AttritionFlag'].drop(
    ['EmployeeCount', 'EmployeeNumber', 'StandardHours', 'AttritionFlag']
).sort_values()

print("\nCorrelation with Employee Attrition:")
print(attrition_corr.round(3))


plt.close('all')

plt.figure(figsize=(10, 8))

sns.barplot(
    x=attrition_corr.values,
    y=attrition_corr.index,
    hue=attrition_corr.index,
    palette='coolwarm',
    legend=False
)

plt.axvline(x=0, color='black', linewidth=1)

plt.title('Correlation of Factors with Employee Attrition')
plt.xlabel('Correlation Coefficient')
plt.ylabel('Factors')

plt.show()

plt.close('all')

age_comparison = df.groupby('Attrition')['Age'].mean()

print("\nAverage Age by Attrition:")
print(age_comparison.round(2))

plt.close('all')

income_comparison = df.groupby('Attrition')['MonthlyIncome'].mean()

print("\nAverage Monthly Income by Attrition:")
print(income_comparison.round(2))

plt.close('all')

experience_comparison = df.groupby('Attrition')['YearsAtCompany'].mean()

print("\nAverage Years at Company by Attrition:")
print(experience_comparison.round(2))

plt.close('all')

distance_comparison = df.groupby('Attrition')['DistanceFromHome'].mean()

print("\nAverage Distance from Home by Attrition:")
print(distance_comparison.round(2))


plt.close('all')

satisfaction_comparison = df.groupby('Attrition')['JobSatisfaction'].mean()

print("\nAverage Job Satisfaction by Attrition:")
print(satisfaction_comparison.round(2))

plt.close('all')

worklife_comparison = df.groupby('Attrition')['WorkLifeBalance'].mean()

print("\nAverage Work-Life Balance by Attrition:")
print(worklife_comparison.round(2))

plt.close('all')

role_comparison = df.groupby('Attrition')['YearsInCurrentRole'].mean()

print("\nAverage Years in Current Role by Attrition:")
print(role_comparison.round(2))

plt.close('all')

promotion_comparison = df.groupby('Attrition')['YearsSinceLastPromotion'].mean()

print("\nAverage Years Since Last Promotion by Attrition:")
print(promotion_comparison.round(2))

plt.close('all')

manager_comparison = df.groupby('Attrition')['YearsWithCurrManager'].mean()

print("\nAverage Years with Current Manager by Attrition:")
print(manager_comparison.round(2))

plt.close('all')

companies_comparison = df.groupby('Attrition')['NumCompaniesWorked'].mean()

print("\nAverage Number of Companies Worked by Attrition:")
print(companies_comparison.round(2))

plt.close('all')

total_experience_comparison = df.groupby('Attrition')['TotalWorkingYears'].mean()

print("\nAverage Total Working Years by Attrition:")
print(total_experience_comparison.round(2))

plt.close('all')

training_comparison = df.groupby('Attrition')['TrainingTimesLastYear'].mean()

print("\nAverage Training Times Last Year by Attrition:")
print(training_comparison.round(2))

plt.close('all')

stock_comparison = df.groupby('Attrition')['StockOptionLevel'].mean()

print("\nAverage Stock Option Level by Attrition:")
print(stock_comparison.round(2))

plt.close('all')

experience_comparison = df.groupby('Attrition')[
    ['TotalWorkingYears', 'YearsAtCompany']
].mean()

print("\nAverage Work Experience by Attrition:")
print(experience_comparison.round(2))

plt.close('all')

daily_rate_comparison = df.groupby('Attrition')['DailyRate'].mean()

print("\nAverage Daily Rate by Attrition:")
print(daily_rate_comparison.round(2))

plt.close('all')

hourly_rate_comparison = df.groupby('Attrition')['HourlyRate'].mean()

print("\nAverage Hourly Rate by Attrition:")
print(hourly_rate_comparison.round(2))

plt.close('all')

environment_comparison = df.groupby('Attrition')['EnvironmentSatisfaction'].mean()

print("\nAverage Environment Satisfaction by Attrition:")
print(environment_comparison.round(2))

plt.close('all')

relationship_comparison = df.groupby('Attrition')['RelationshipSatisfaction'].mean()

print("\nAverage Relationship Satisfaction by Attrition:")
print(relationship_comparison.round(2))

plt.close('all')

involvement_comparison = df.groupby('Attrition')['JobInvolvement'].mean()

print("\nAverage Job Involvement by Attrition:")
print(involvement_comparison.round(2))

plt.close('all')

salary_hike_comparison = df.groupby('Attrition')['PercentSalaryHike'].mean()

print("\nAverage Salary Hike by Attrition:")
print(salary_hike_comparison.round(2))

plt.close('all')

performance_comparison = df.groupby('Attrition')['PerformanceRating'].mean()

print("\nAverage Performance Rating by Attrition:")
print(performance_comparison.round(2))

plt.close('all')

key_factors = [
    'Age',
    'MonthlyIncome',
    'YearsAtCompany',
    'TotalWorkingYears',
    'JobSatisfaction',
    'WorkLifeBalance',
]

summary = df.groupby('Attrition')[key_factors].mean().T

print("\nKey Factors Comparison:")
print(summary.round(2))

plt.close('all')

key_factors = [
    'Age',
    'MonthlyIncome',
    'YearsAtCompany',
    'TotalWorkingYears',
    'JobSatisfaction',
    'WorkLifeBalance'
]

summary = df.groupby('Attrition')[key_factors].mean().T

print("\nKey Factors Comparison:")
print(summary.round(2))

overtime_summary = pd.crosstab(
    df['Attrition'],
    df['OverTime'],
    normalize='index'
) * 100

print("\nOvertime Distribution by Attrition (%):")
print(overtime_summary.round(2))

plt.close('all')

print("\nTop 5 Negative Correlations with Attrition:")
print(attrition_corr.head(5).round(3))

print("\nTop 5 Positive Correlations with Attrition:")
print(attrition_corr.tail(5).sort_values(ascending=False).round(3))

plt.close('all')

top_factors = pd.concat([
    attrition_corr.head(5),
    attrition_corr.tail(5)
])

plt.figure(figsize=(10, 6))

sns.barplot(
    x=top_factors.values,
    y=top_factors.index,
    hue=top_factors.index,
    palette='coolwarm',
    legend=False
)

plt.axvline(x=0, color='black', linewidth=1)

plt.title('Top 10 Factors Associated with Employee Attrition')
plt.xlabel('Correlation Coefficient')
plt.ylabel('Factors')

plt.show()


with pd.ExcelWriter('Employee_Attrition_Python_Analysis.xlsx') as writer:

    summary.to_excel(writer, sheet_name='Key Factors')

    overtime_summary.to_excel(writer, sheet_name='Overtime Analysis')

    attrition_corr.to_frame(
        name='Correlation'
    ).to_excel(writer, sheet_name='Attrition Correlation')

    age_comparison.to_frame(
        name='Average Age'
    ).to_excel(writer, sheet_name='Age Comparison')

    income_comparison.to_frame(
        name='Average Income'
    ).to_excel(writer, sheet_name='Income Comparison')

print("Analysis results exported successfully!")

df.to_csv(
    'Employee_Attrition_Final_Dataset.csv',
    index=False
)

print("Final dataset exported successfully!")
print("Dataset shape:", df.shape)


final_df = pd.read_csv('Employee_Attrition_Final_Dataset.csv')

print("Dataset Shape:", final_df.shape)

print("\nFinal Dataset Columns:")
print(final_df.columns.tolist())

print("\nFirst 5 Rows:")
print(final_df.head())

print("\nFinal Attrition Count:")
print(final_df['Attrition'].value_counts())

print("\nFinal Attrition Percentage:")
print(
    (final_df['Attrition'].value_counts(normalize=True) * 100).round(2)
)


final_df.to_csv("outputs/final_employee_data.csv", index=False)