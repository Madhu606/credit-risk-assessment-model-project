import pandas as pd
import mysql.connector

df = pd.read_csv(r"C:\Users\Madhu\OneDrive\Documents\GitHub\customer_lifetime_value.py\archive\credit_risk_assessment_project\credit_risk_dataset.csv")

df = df.fillna(0)

# ✅ Select only needed columns
df = df[[
    'person_age',
    'person_income',
    'person_home_ownership',
    'person_emp_length',
    'loan_intent',
    'loan_amnt',
    'loan_int_rate',
    'loan_status',
    'loan_percent_income'
]]

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Riya@098",
    database="credit_db"
)

cursor = conn.cursor()

cursor.execute("TRUNCATE TABLE credit_data")

data = list(df.itertuples(index=False, name=None))

cursor.executemany("""
INSERT INTO credit_data 
(person_age, person_income, person_home_ownership, person_emp_length, loan_intent, loan_amnt, loan_int_rate, loan_status, loan_percent_income)
VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
""", data)

conn.commit()
print("✅ DONE!")