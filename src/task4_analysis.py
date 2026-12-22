#!/usr/bin/env python
# coding: utf-8

# In[1]:


print("Task 4 Notebook Started Successfully!")


# In[2]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

print("Libraries imported successfully!")


# In[3]:


df = pd.read_csv("../data/employees.csv")

print("Employee Dataset:")
display(df.head())

print("Dataset Shape:", df.shape)

print("Column Names:", df.columns.tolist())


# In[4]:


print("Dataset Information:")
df.info()

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())


# In[5]:


df = df.drop_duplicates()

if "salary" in df.columns:
    df["salary"] = pd.to_numeric(
        df["salary"], errors="coerce"
    )

    median_salary = df["salary"].median()

    df["salary"] = df["salary"].fillna(median_salary)

print("Data cleaning completed!")
display(df.head())


# In[6]:


if "city" in df.columns:
    chennai = df[
        df["city"].astype(str).str.strip().str.lower() == "chennai"
    ]

    print("Employees from Chennai:")
    display(chennai)
else:
    print("City column not found")


# In[7]:


if "salary" in df.columns:
    print("Average Salary:", df["salary"].mean())
    print("Maximum Salary:", df["salary"].max())
    print("Minimum Salary:", df["salary"].min())
else:
    print("Salary column not found")


# In[8]:


get_ipython().run_line_magic('timeit', 'df["salary"].mean()')


# In[9]:


if "city" in df.columns:
    df["city"].value_counts().plot(
        kind="bar",
        title="Number of Employees by City",
        figsize=(8, 5)
    )

    plt.xlabel("City")
    plt.ylabel("Number of Employees")
    plt.tight_layout()
    plt.show()


# # Conclusion
# 
# 1. Employee data was successfully loaded using Pandas.
# 2. Missing values and duplicate records were inspected.
# 3. Duplicate records were removed.
# 4. Employees from Chennai were identified.
# 5. Employee salary statistics and city-wise visualization were completed.

# 
