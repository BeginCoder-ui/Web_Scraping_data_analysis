# Internshala Internship Data Scraping & Analysis

A Python-based data analytics project that scrapes internship listings from **Internshala (Delhi internships)**, cleans and processes the data, and performs **exploratory data analysis (EDA)** to identify the most demanded skills, highest-paying skills, and stipend trends.

## Project Overview

The project automates the process of collecting internship data from Internshala and converts raw web content into a structured dataset for analysis. It demonstrates the complete analytics workflow:

- Web scraping
- Data cleaning
- Data transformation
- Exploratory data analysis
- Data visualization

## Features

- Scrapes internship titles, company names, stipends, and required skills.
- Cleans stipend values and converts them into numeric format.
- Calculates the **average stipend** for each internship.
- Explodes multi-skill entries into individual skill records.
- Generates visual insights using **Matplotlib**.

## Technologies Used

- **Python**
- **Requests**
- **BeautifulSoup (bs4)**
- **Pandas**
- **Matplotlib**

## Project Workflow

1. **Data Collection**
   - Scrapes internship listings from Internshala.
   - Extracts internship title, company name, stipend, and required skills.

2. **Data Cleaning**
   - Removes currency symbols and formatting from stipend values.
   - Splits stipend ranges into minimum and maximum values.
   - Computes an average stipend for analysis.

3. **Data Transformation**
   - Converts skill lists into individual records.
   - Creates a clean analytical dataset.

4. **Data Visualization**
   - Top 10 most demanded skills
   - Top 10 highest-paying skills
   - Distribution of internship stipends
   - Skill demand vs average stipend

## Sample Output

The project creates a cleaned dataset:

`Internshala_scraped_data.csv`

Example columns:

| Title_Of_Internships | Company_Name | Average_Stipend | Skills_Required |
|----------------------|--------------|-----------------|-----------------|
| Data Analyst Intern | ABC Company | 12000 | Python, Excel |

## Visualizations

The project generates the following graphs:

- **Top 10 Most Demanded Skills**
- **Top 10 Highest Paying Skills**
- **Distribution of Internship Stipends**
- **Skill Demand vs Average Stipend**

## How to Run

1. Clone the repository:

```bash
git clone https://github.com/yourusername/internshala-data-analysis.git
```

2. Install dependencies:

```bash
pip install requests beautifulsoup4 pandas matplotlib
```

3. Run the script:

```bash
python internshala_analysis.py
```

## Project Structure

```text
internshala-data-analysis/
│
├── internshala_analysis.py
├── Internshala_scraped_data.csv
├── README.md
└── images/
    ├── top_skills.png
    ├── top_paying_skills.png
    ├── stipend_distribution.png
    └── skill_vs_stipend.png
```

## Learning Outcomes

Through this project I practiced:

- Web scraping with BeautifulSoup
- HTTP requests using Requests
- Data manipulation using Pandas
- Cleaning real-world datasets
- Exploratory Data Analysis (EDA)
- Creating visualizations with Matplotlib
- Organizing a reproducible Python data project

## Author

**Mohammad Alimuddin Ahsan**  
B.Tech Computer Science and Engineering  
Jamia Hamdard University
