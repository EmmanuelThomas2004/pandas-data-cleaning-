import pandas as pd

data = {
    "Employee ID": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 110, 112, 113, 114, 115],

    "Name": [
        "  Rahul Sharma ", "Priya Nair", "Arun Kumar ", " Sneha Roy",
        "Vijay Das", None, " Anjali Menon ", "Rahul Verma", "Meera Joseph",
        "John Mathew", "John Mathew", "  Neha Singh", "Arjun Paul ", "Diya Thomas", "  Amal Raj "
    ],

    "Department": [
        " it", "HR", "Finance ", "hr", None,
        "IT ", "Marketing", "marketing ", "FINANCE", "IT",
        "IT", " HR ", "Sales", "sales ", "IT"
    ],

    "Salary": [
        45000, "52000", 60000, None, 55000,
        -30000, "48000", 75000, 1200000, 50000,
        50000, "65000", None, 70000, 42000
    ],

    "Age": [
        25, 28, 30, 26, 35,
        22, 29, 150, 31, 27,
        27, None, 40, 24, 17
    ],

    "Joining Date": [
        "2022-01-15", "15/03/2023", "2021-07-10", "invalid_date",
        "2020-11-25", "2023-06-01", None, "2022/08/12",
        "2019-05-20", "2023-01-10", "2023-01-10", "2022-09-15",
        "2021-12-01", "2024-02-30", "2023-07-18"
    ],

    "Email": [
        " RAHUL@gmail.com ", "priya@gmail.com", "arun@gmail.com ",
        None, "vijay@gmail.com", "anjali@gmail.com", " ANJALI@GMAIL.COM",
        "rahul.verma@gmail.com", "meera@gmail.com", "john@gmail.com",
        "john@gmail.com", "neha@gmail.com", "arjun@gmail.com",
        "diya@gmail.com", "amal@gmail.com"
    ],

    "Performance Score": [
        4.5, 4.2, None, 3.8, 4.0,
        "4.1", 3.9, 5.0, 4.7, 4.3,
        4.3, 3.5, "excellent", 4.6, 3.7
    ],

    "Temporary Notes": [
        "Good", None, "Review", "Good", None,
        "New", "Excellent", None, "Senior", "Good",
        "Good", None, "Promotion", "Good", None
    ]
}
pd.set_option('display.max_columns', None)
df = pd.DataFrame(data)
print("#" * 100)
print(df)
print(df.shape)
print(df.columns)
print(df.info)
print(df.describe())
print(df.dtypes)
Nullcount = df.isna().sum()
print(Nullcount)
df["Salary"] = df["Salary"].fillna(df["Salary"].median())
df = df.drop_duplicates(keep="first")
dupcount = df.duplicated().sum()
print(dupcount)
for col  in  ["Name", "Department"]:
    df[col] =  df[col].str.strip()
df["Department"] = df["Department"].str.upper()
df.columns  = df.columns.str.strip().str.replace("_"," ")
print(type(df))
for col in ["Salary","Age","Performance Score"]:
    df[col] = pd.to_numeric(df[col],errors="coerce")
df["Joining Date"] = pd.to_datetime(df["Joining Date"],errors="coerce")
identify = df[(df["Salary"] < 0)]
identify2 = df[(df["Age"] < 18) | (df["Age"] > 65)]
df["Email"] = df["Email"].str.strip()
summary = pd.DataFrame({
    "Missing Values": df.isnull().sum(),
    "Data Types": df.dtypes
})

print(summary)
print("Duplicate Rows:", df.duplicated().sum())
print("Dataset Shape:", df.shape)




