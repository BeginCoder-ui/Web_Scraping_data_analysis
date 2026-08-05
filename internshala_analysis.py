# ==========================================
# Internshala Internship Data Scraping & Analysis
# ==========================================

import requests
from bs4 import BeautifulSoup
import pandas as pd
import matplotlib.pyplot as plt
import ast

# ------------------------------------------
# Step 1: Scrape Internship Data
# ------------------------------------------

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9"
}

url = "https://internshala.com/internships/internship-in-delhi/"
content = requests.get(url, headers=headers)
soup = BeautifulSoup(content.text, "html.parser")

# Internship Titles
h3s = soup.find_all("h3", class_="job-internship-name")
Title_Of_Internships = [data.text.strip() for data in h3s]

# Company Names
p_s = [data.text.strip() for data in soup.find_all("p", class_="company-name")]

# Stipends
stipend = [data.text.strip() for data in soup.find_all("span", class_="stipend")]

# Skills Required
job_skill = soup.find_all("div", class_="job_skills")
skills_required = []

for item in job_skill:
    skills_required.append(
        [data.text.strip() for data in item.find_all("div", class_="job_skill")]
    )

# ------------------------------------------
# Step 2: Create DataFrame
# ------------------------------------------

df = pd.DataFrame({
    "Title_Of_Internships": Title_Of_Internships,
    "Company_Name": p_s,
    "Stipend": stipend,
    "Skills_Required": skills_required
})

# ------------------------------------------
# Step 3: Clean Stipend Data
# ------------------------------------------

df["Stipend"] = (
    df["Stipend"]
    .str.replace("₹", "", regex=False)
    .str.replace(",", "", regex=False)
    .str.replace("month", "", regex=False)
    .str.replace("/", "", regex=False)
)

df[["Stipend_min", "Stipend_max"]] = df["Stipend"].str.split("-", expand=True)

df["Stipend_min"] = pd.to_numeric(df["Stipend_min"].str.strip(), errors="coerce")
df["Stipend_max"] = pd.to_numeric(df["Stipend_max"].str.strip(), errors="coerce")

df["Stipend_max"] = df["Stipend_max"].fillna(df["Stipend_min"])

df["Average_Stipend"] = (df["Stipend_min"] + df["Stipend_max"]) / 2

# Save cleaned data
df.to_csv("Internshala_scraped_data.csv", index=False)

# ------------------------------------------
# Step 4: Prepare Data for Analysis
# ------------------------------------------

df["Skills_Required"] = df["Skills_Required"].apply(lambda x: x if isinstance(x, list) else ast.literal_eval(x))
df_exploded = df.explode("Skills_Required")

# ------------------------------------------
# Basic Statistics
# ------------------------------------------

print("Average Internship Stipend:", df["Average_Stipend"].mean())

print("\nAverage Stipend by Internship Title:")
print(df.groupby("Title_Of_Internships")["Average_Stipend"].mean())

# ------------------------------------------
# Graph 1: Top 10 Most Demanded Skills
# ------------------------------------------

top_skills = (
    df_exploded["Skills_Required"]
    .value_counts()
    .head(10)
)

plt.figure(figsize=(8,5))
plt.bar(top_skills.index, top_skills.values)
plt.xticks(rotation=40, ha="right")
plt.xlabel("Skills")
plt.ylabel("Number of Internships")
plt.title("Top 10 Most Demanded Skills")
plt.tight_layout()
plt.show()

# ------------------------------------------
# Graph 2: Top 10 Highest Paying Skills
# ------------------------------------------

top_paying = (
    df_exploded
    .groupby("Skills_Required")["Average_Stipend"]
    .mean()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(8,5))
plt.bar(top_paying.index, top_paying.values)
plt.xticks(rotation=40, ha="right")
plt.xlabel("Skills")
plt.ylabel("Average Stipend (INR)")
plt.title("Top 10 Highest Paying Skills")
plt.tight_layout()
plt.show()

# ------------------------------------------
# Graph 3: Distribution of Internship Stipends
# ------------------------------------------

plt.figure(figsize=(8,5))
plt.hist(df["Average_Stipend"], bins=12)
plt.xlabel("Average Stipend (INR)")
plt.ylabel("Number of Internships")
plt.title("Distribution of Internship Stipends")
plt.xticks(range(0, 25000, 2500))
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.show()

# ------------------------------------------
# Graph 4: Skill Demand vs Average Stipend
# ------------------------------------------

skill_analysis = (
    df_exploded
    .groupby("Skills_Required")
    .agg(
        internship_count=("Average_Stipend", "count"),
        avg_stipend=("Average_Stipend", "mean")
    )
)

plt.figure(figsize=(8,5))
plt.scatter(skill_analysis["internship_count"], skill_analysis["avg_stipend"])
plt.xlabel("Internship Count")
plt.ylabel("Average Stipend (INR)")
plt.title("Skill Demand vs Average Stipend")
plt.tight_layout()
plt.show()
