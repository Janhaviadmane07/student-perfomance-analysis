# student-perfomance-analysis
# Student Performance Data Analysis

### Data Cleaning, Statistical Analysis & Department-wise Performance Evaluation Using Python

## Overview

This project focuses on analyzing student academic performance using Python and its powerful data analysis libraries, **Pandas and NumPy**.

It processes student performance datasets, handles missing values, removes duplicate records, calculates subject-wise averages, and evaluates department-level academic performance through statistical analysis.

The project demonstrates fundamental data analytics techniques and provides a structured approach to transforming raw student records into meaningful statistical insights.

## Technologies Used

- **Programming Language:** Python
- **Data Manipulation:** Pandas
- **Numerical Computing:** NumPy
- **Dataset Format:** CSV
- **Development Environment:** Jupyter Notebook / Python IDE

## Key Features

### 1. Data Loading and Preprocessing
- Import student records from CSV files.
- Remove duplicate records.
- Handle missing numerical values using column-wise mean imputation.
- Prepare clean datasets for further analysis.

### 2. Student Performance Analysis
- Calculate individual student averages.
- Analyze performance across:
  - Mathematics
  - Science
  - English
- Generate an additional Average column to evaluate overall academic performance.

### 3. Department-wise Analysis
- Group student records by department.
- Calculate average marks in each subject.
- Evaluate overall average performance across departments.

### 4. Statistical Analysis Using NumPy

Perform numerical analysis on student marks using:

| Statistical Measure | Description |
|---|---|
| Mean | Calculates average marks |
| Maximum | Identifies the highest marks |
| Minimum | Identifies the lowest marks |
| Standard Deviation | Measures variation in marks |

## Project Structure

```text
Student-Performance-Analysis/
│
├── analysis.py
├── student_data.csv
└── README.md
```

## Dataset Requirements

The input CSV dataset should contain the following columns:

| Column | Description |
|---|---|
| Math | Mathematics marks |
| Science | Science marks |
| English | English marks |
| Department | Student department |

**Note:** The CSV file should contain numerical values in the subject columns.

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
```

### 2. Navigate to the Project Directory

```bash
cd Student-Performance-Analysis
```

### 3. Install Required Libraries

```bash
pip install pandas numpy
```

### 4. Prepare the Dataset

Place your student dataset in CSV format in the project directory.

### 5. Execute the Python Script

```bash
python analysis.py
```

The script contains reusable functions for loading, preprocessing, and analyzing student performance data.

## Learning Outcomes

This project provides practical experience in:

- Python-based data analysis.
- Data cleaning and preprocessing.
- Handling missing values and duplicate records.
- Data grouping and aggregation using Pandas.
- Statistical computations using NumPy.
- Working with structured CSV datasets.
- Developing reusable data analysis functions.

## Future Enhancements

- Introduce graphical data visualizations using Matplotlib and Seaborn.
- Generate department-wise performance comparison charts.
- Add student ranking and performance categorization.
- Develop an interactive dashboard.
- Export analytical reports into CSV and PDF formats.

## Author

**Janhavi Admane**

AI & Machine Learning Student | Aspiring AI/ML Engineer

Interested in Artificial Intelligence, Machine Learning, Data Analytics, Deep Learning, and Full-Stack Development.

---

*Developed as part of my continuous learning journey in Python programming and data analytics.*
