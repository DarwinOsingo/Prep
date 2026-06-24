import pandas as pd

# ── Load the CSV ───────────────────────────────────────────────────────────────
dataframe = pd.read_csv("employees.csv")

print("=" * 50)
print("FULL DATASET")
print("=" * 50)
print(dataframe)
print()


# ── TASK 1 — Basic exploration ─────────────────────────────────────────────────
# How many rows and columns are in the dataset?
print("=" * 50)
print("TASK 1 — Shape of the dataset")
print("=" * 50)
print(dataframe.shape)  # (rows, columns)
print()


# ── TASK 2 — Filter active employees only ─────────────────────────────────────
print("=" * 50)
print("TASK 2 — Active employees only")
print("=" * 50)
active_employees = dataframe[dataframe["is_active"] == True]
print(active_employees)
print()


# ── TASK 3 — Average salary per department ────────────────────────────────────
print("=" * 50)
print("TASK 3 — Average salary per department")
print("=" * 50)
average_salaries = dataframe.groupby("department")["salary"].mean()
print(average_salaries)
print()


# ── TASK 4 — Highest paid employee per department ─────────────────────────────
print("=" * 50)
print("TASK 4 — Highest paid employee per department")
print("=" * 50)
highest_paid = dataframe.loc[dataframe.groupby("department")["salary"].idxmax()]
print(highest_paid[["name", "department", "salary"]])
print()


# ── TASK 5 — Employees with performance score above 85 ────────────────────────
print("=" * 50)
print("TASK 5 — High performers (score > 85)")
print("=" * 50)
high_performers = dataframe[dataframe["performance_score"] > 85]
print(high_performers[["name", "department", "performance_score"]])
print()


# ── TASK 6 — Sort all employees by salary, highest first ──────────────────────
print("=" * 50)
print("TASK 6 — All employees sorted by salary (highest first)")
print("=" * 50)
sorted_employees = dataframe.sort_values("salary", ascending=False)
print(sorted_employees[["name", "department", "salary"]])
print()


# ── TASK 7 — Count employees per city ─────────────────────────────────────────
print("=" * 50)
print("TASK 7 — Number of employees per city")
print("=" * 50)
city_counts = dataframe.groupby("city")["name"].count()
print(city_counts)
print()


# ── TASK 8 — Add a new column: seniority level ────────────────────────────────
print("=" * 50)
print("TASK 8 — Seniority level based on years of experience")
print("=" * 50)

def get_seniority(years):
    if years <= 2:
        return "Junior"
    elif years <= 6:
        return "Mid-level"
    else:
        return "Senior"

dataframe["seniority"] = dataframe["years_experience"].apply(get_seniority)
print(dataframe[["name", "years_experience", "seniority"]])
print()


# ── TASK 9 — Average performance score per city ───────────────────────────────
print("=" * 50)
print("TASK 9 — Average performance score per city")
print("=" * 50)
avg_performance_per_city = dataframe.groupby("city")["performance_score"].mean().round(2)
print(avg_performance_per_city)
print()


# ── TASK 10 — Total salary cost per department ────────────────────────────────
print("=" * 50)
print("TASK 10 — Total salary cost per department")
print("=" * 50)
total_salary_per_department = dataframe.groupby("department")["salary"].sum()
print(total_salary_per_department)
print()