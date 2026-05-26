import pandas as pd
import matplotlib.pyplot as plt
import mysql.connector

# Connect to DB
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Riya@098",
    database="credit_db"
)

cursor = conn.cursor()
cursor.execute("SELECT * FROM credit_data")
data = cursor.fetchall()

# Convert to DataFrame
df = pd.DataFrame(data, columns=[
   'person_age',
   'person_income',
   'person_home_ownership',
   'person_emp_length',
   'loan_intent',
   'loan_amnt',
   'loan_int_rate',
   'loan_status',
   'loan_percent_income'
])

print(df.head())


# 1 Histogram ( Loan Amount Distribution)
df['loan_amnt'].hist()
plt.title("Loan Amount Distribution")
plt.show()

# 2 Bar Chart ( Loan Intent Distribution)
df['loan_intent'].value_counts().plot(kind='bar')
plt.title("Loan Intent Distribution")
plt.xlabel("Loan Intent")
plt.ylabel("Count")
plt.show()

# 3 Scatter Plot ( Income vs Loan Amount)
plt.scatter(df['person_income'], df['loan_amnt'])
plt.xlabel("Income")
plt.ylabel("Loan Amount")
plt.title("Income vs Loan Amount")
plt.show()

# 4 Pie Chart ( Defaulted vs Non-Defaulted Loans)
df['loan_status'].value_counts().plot(kind='pie', autopct='%1.1f%%')
plt.title("Loan Default Distribution")
plt.show()

# Train a simple model 

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

df.columns = df.columns.str.strip()
df=df.dropna(subset=['loan_status'])

X = df[['person_income', 'loan_amnt', 'loan_int_rate']]
y = df['loan_status']
X = X.fillna(X.mean())

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

print("Model Accuracy:", model.score(X_test, y_test))

y_pred = model.predict(X_test)
print(y_pred[:10])

print("Actual:", y_test.values[:10])
print("Predicted:", y_pred[:10])
