USE hr_attrition_db;

SELECT Attrition, COUNT(*) AS employee_count
FROM hr_attrition_db.employees
GROUP BY Attrition;

SELECT *
FROM employees
WHERE Attrition = 'Yes';

SELECT Age, Department, JobRole
FROM employees
WHERE Attrition = 'Yes';

DESCRIBE employees;

SELECT Department, COUNT(*) AS employees_left
FROM employees
WHERE Attrition = 'Yes'
GROUP BY Department;

SELECT
	Department,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
    SUM(CASE WHEN Attrition = 'No' THEN 1 ELSE 0 END) AS employees_stayed
FROM employees
GROUP BY Department;

SELECT
	Department,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
    ROUND(
		SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*),
        2
	) AS attrition_rate
FROM employees
GROUP BY Department;

SELECT 
	JobRole,
	COUNT(*) AS total_employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS employee_left,
    ROUND(
		 SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*),
         2
	) AS attrition_rate
FROM employees
GROUP BY JobRole
ORDER BY attrition_rate DESC;

SELECT
	JobRole,
    COUNT(*) AS employee_left
FROM employees
WHERE Attrition = 'Yes'
AND OverTime = 'Yes'
GROUP BY JobRole
ORDER BY COUNT(*) DESC;

SELECT 
	MaritalStatus,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
    ROUND(
		SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*),
        2
	) AS attrition_rate
FROM employees
GROUP BY MaritalStatus
ORDER BY attrition_rate DESC; 

SELECT
	CASE
		WHEN Age BETWEEN 18 AND 22 THEN '18-22'
        WHEN Age BETWEEN 23 AND 27 THEN '23-27'
        WHEN Age BETWEEN 28 AND 32 THEN '28-32'
        WHEN Age BETWEEN 33 AND 37 THEN '33-37'
        WHEN Age BETWEEN 38 AND 42 THEN '38-42'
        WHEN Age BETWEEN 43 AND 47 THEN '43-47'
        WHEN Age BETWEEN 48 AND 52 THEN '48-52'
        WHEN Age BETWEEN 53 AND 57 THEN '53-57'
        WHEN Age BETWEEN 58 AND 62 THEN '58-62'
	END AS Age_Group,
    COUNT(*) AS employees_left,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
    ROUND(
		SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*),
        2
	) AS attrition_rate
FROM employees
GROUP BY age_group
ORDER BY attrition_rate DESC;

DESCRIBE employees

SELECT `ï»¿Age`
FROM employees
LIMIT 5;

ALTER TABLE employees
CHANGE COLUMN `ï»¿Age` `Age` INT;

SELECT
    CASE
        WHEN Age BETWEEN 18 AND 22 THEN '18-22'
        WHEN Age BETWEEN 23 AND 27 THEN '23-27'
        WHEN Age BETWEEN 28 AND 32 THEN '28-32'
        WHEN Age BETWEEN 33 AND 37 THEN '33-37'
        WHEN Age BETWEEN 38 AND 42 THEN '38-42'
        WHEN Age BETWEEN 43 AND 47 THEN '43-47'
        WHEN Age BETWEEN 48 AND 52 THEN '48-52'
        WHEN Age BETWEEN 53 AND 57 THEN '53-57'
        WHEN Age BETWEEN 58 AND 62 THEN '58-62'
        ELSE 'Other'
    END AS age_group,

    COUNT(*) AS total_employees,

    SUM(CASE WHEN Attrition = 'Yes'
        THEN 1 ELSE 0 END) AS employees_left,

    ROUND(
        SUM(CASE WHEN Attrition = 'Yes'
            THEN 1 ELSE 0 END) * 100.0 / COUNT(*),
        2
    ) AS attrition_rate

FROM employees
GROUP BY age_group
ORDER BY attrition_rate DESC;

SELECT
	JobSatisfaction,
    COUNT(*) AS total_employees
FROM employees
GROUP BY JobSatisfaction;

SELECT
	JobSatisfaction,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left
FROM employees
GROUP BY JobSatisfaction;

SELECT
	JobSatisfaction,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
    ROUND(
		SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        *100.0 / COUNT(*),
        2
	) AS attrition_rate 
FROM employees
GROUP BY JobSatisfaction
ORDER BY attrition_rate DESC;

SELECT
	EducationField,
    COUNT(*) AS total_employees
FROM employees
GROUP BY EducationField;

SELECT
	EducationField,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left
FROM employees
GROUP BY EducationField;

SELECT
	EducationField,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
    ROUND(
		SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*),
        2
	) AS attrition_rate
FROM employees
GROUP BY EducationField
ORDER BY attrition_rate DESC;

SELECT
	BusinessTravel,
    COUNT(*) AS total_employees
FROM employees
GROUP BY BusinessTravel;


SELECT
    BusinessTravel,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left
FROM employees
GROUP BY BusinessTravel;


SELECT
    BusinessTravel,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*),
        2
    ) AS attrition_rate
FROM employees
GROUP BY BusinessTravel
ORDER BY attrition_rate DESC;


SELECT
    JobLevel,
    COUNT(*) AS total_employees
FROM employees
GROUP BY JobLevel;


SELECT
    JobLevel,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left
FROM employees
GROUP BY JobLevel;


SELECT
    JobLevel,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*),
        2
    ) AS attrition_rate
FROM employees
GROUP BY JobLevel
ORDER BY attrition_rate DESC;

SELECT 
	CASE
		WHEN MonthlyIncome BETWEEN 1000 AND 3999 THEN '1000-3999'
		WHEN MonthlyIncome BETWEEN 4000 AND 6999 THEN '4000-6999'
		WHEN MonthlyIncome BETWEEN 7000 AND 9999 THEN '7000-9999'
		WHEN MonthlyIncome BETWEEN 10000 AND 12999 THEN '10000-12999'
		WHEN MonthlyIncome BETWEEN 13000 AND 15999 THEN '13000-15999'
		WHEN MonthlyIncome BETWEEN 16000 AND 18999 THEN '16000-18999'
		WHEN MonthlyIncome BETWEEN 19000 AND 21999 THEN '19000-21999'
    ELSE 'Other'
	END AS 'income_group' ,
	COUNT(*) AS total_employees
FROM employees
GROUP BY income_group
ORDER BY income_group;

SELECT
    CASE
        WHEN MonthlyIncome BETWEEN 1000 AND 3999 THEN '1000-3999'
        WHEN MonthlyIncome BETWEEN 4000 AND 6999 THEN '4000-6999'
        WHEN MonthlyIncome BETWEEN 7000 AND 9999 THEN '7000-9999'
        WHEN MonthlyIncome BETWEEN 10000 AND 12999 THEN '10000-12999'
        WHEN MonthlyIncome BETWEEN 13000 AND 15999 THEN '13000-15999'
        WHEN MonthlyIncome BETWEEN 16000 AND 18999 THEN '16000-18999'
        WHEN MonthlyIncome BETWEEN 19000 AND 21999 THEN '19000-21999'
        ELSE 'Other'
    END AS income_group,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
    ROUND(
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
    * 100.0 / COUNT(*), 2
) AS attrition_rate
FROM employees
GROUP BY income_group;

SELECT
    CASE
        WHEN YearsAtCompany BETWEEN 0 AND 4 THEN '0-4 Years'
        WHEN YearsAtCompany BETWEEN 5 AND 9 THEN '5-9 Years'
        WHEN YearsAtCompany BETWEEN 10 AND 14 THEN '10-14 Years'
        WHEN YearsAtCompany BETWEEN 15 AND 19 THEN '15-19 Years'
        WHEN YearsAtCompany BETWEEN 20 AND 24 THEN '20-24 Years'
        ELSE '25+ Years'
    END AS experience_group,
    COUNT(*) AS total_employees
FROM employees
GROUP BY experience_group
ORDER BY MIN(YearsAtCompany);
SELECT
    CASE
        WHEN YearsAtCompany BETWEEN 0 AND 4 THEN '0-4 Years'
        WHEN YearsAtCompany BETWEEN 5 AND 9 THEN '5-9 Years'
        WHEN YearsAtCompany BETWEEN 10 AND 14 THEN '10-14 Years'
        WHEN YearsAtCompany BETWEEN 15 AND 19 THEN '15-19 Years'
        WHEN YearsAtCompany BETWEEN 20 AND 24 THEN '20-24 Years'
        ELSE '25+ Years'
    END AS experience_group,
	COUNT(*) AS total_employees,
	SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
	ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS attrition_rate
FROM employees
GROUP BY experience_group
ORDER BY MIN(YearsAtCompany);

SELECT
    CASE
        WHEN DistanceFromHome BETWEEN 1 AND 5 THEN '1-5'
        WHEN DistanceFromHome BETWEEN 6 AND 10 THEN '6-10'
        WHEN DistanceFromHome BETWEEN 11 AND 15 THEN '11-15'
        WHEN DistanceFromHome BETWEEN 16 AND 20 THEN '16-20'
        WHEN DistanceFromHome BETWEEN 21 AND 25 THEN '21-25'
        ELSE '26+'
    END AS distance_group,
    COUNT(*) AS total_employees
FROM employees
GROUP BY distance_group
ORDER BY MIN(DistanceFromHome);

SELECT
    CASE
        WHEN DistanceFromHome BETWEEN 1 AND 5 THEN '1-5'
        WHEN DistanceFromHome BETWEEN 6 AND 10 THEN '6-10'
        WHEN DistanceFromHome BETWEEN 11 AND 15 THEN '11-15'
        WHEN DistanceFromHome BETWEEN 16 AND 20 THEN '16-20'
        WHEN DistanceFromHome BETWEEN 21 AND 25 THEN '21-25'
        ELSE '26+'
    END AS distance_group,

    COUNT(*) AS total_employees,

    SUM(
        CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END
    ) AS employees_left,

    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS attrition_rate

FROM employees
GROUP BY distance_group
ORDER BY MIN(DistanceFromHome);

SELECT
    Gender,
    COUNT(*) AS total_employees
FROM employees
GROUP BY Gender;

SELECT
    Gender,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS attrition_rate
FROM employees
GROUP BY Gender
ORDER BY attrition_rate DESC;






