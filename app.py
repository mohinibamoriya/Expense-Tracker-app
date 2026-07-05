import streamlit as st
import mysql.connector
import pandas as pd

# ---------------- DATABASE CONNECTION ----------------
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Mohini@270407",
    database="expense_tracker"
)

cursor = connection.cursor()

# ---------------- CREATE TABLE ----------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS transactions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    transaction_date DATE,
    type VARCHAR(20),
    category VARCHAR(50),
    amount DECIMAL(10,2),
    note VARCHAR(255)
)
""")

# ---------------- APP UI ----------------
st.title("💰 Expense Tracker App")

menu = st.sidebar.selectbox(
    "Choose Option",
    ["Add Expense", "Add Income", "View Transactions"]
)

# ---------------- ADD EXPENSE ----------------
if menu == "Add Expense":
    st.subheader("Add Expense")

    date = st.date_input("Select Date")
    category = st.text_input("Category (Food, Travel, etc)")
    amount = st.number_input("Amount", min_value=0.0)
    note = st.text_input("Note")

    if st.button("Add Expense"):
        query = """
        INSERT INTO transactions (transaction_date, type, category, amount, note)
        VALUES (%s, %s, %s, %s, %s)
        """
        values = (date, "Expense", category, amount, note)

        cursor.execute(query, values)
        connection.commit()

        st.success("Expense Added Successfully!")

# ---------------- ADD INCOME ----------------
if menu == "Add Income":
    st.subheader("Add Income")

    date = st.date_input("Select Date")
    category = st.text_input("Source (Salary, Bonus, etc)")
    amount = st.number_input("Amount", min_value=0.0)
    note = st.text_input("Note")

    if st.button("Add Income"):
        query = """
        INSERT INTO transactions (transaction_date, type, category, amount, note)
        VALUES (%s, %s, %s, %s, %s)
        """
        values = (date, "Income", category, amount, note)

        cursor.execute(query, values)
        connection.commit()

        st.success("Income Added Successfully!")

# ---------------- VIEW DATA ----------------
if menu == "View Transactions":
    st.subheader("All Transactions")

    cursor.execute("SELECT * FROM transactions")
    data = cursor.fetchall()

    df = pd.DataFrame(
        data,
        columns=["ID", "Date", "Type", "Category", "Amount", "Note"]
    )

    st.dataframe(df)