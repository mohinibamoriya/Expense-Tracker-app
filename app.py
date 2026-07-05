import streamlit as st
import mysql.connector
import pandas as pd
import matplotlib.pyplot as plt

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

st.title("💰 Expense Tracker App")

# ---------------- SIDEBAR MENU ----------------
menu = st.sidebar.selectbox(
    "Menu",
    ["Add Transaction", "View Transactions", "Summary", "Delete Transaction"]
)

# ---------------- ADD TRANSACTION ----------------
if menu == "Add Transaction":
    st.subheader("Add Income / Expense")

    date = st.date_input("Date")
    t_type = st.selectbox("Type", ["Income", "Expense"])
    category = st.text_input("Category")
    amount = st.number_input("Amount", min_value=0.0)
    note = st.text_input("Note")

    if st.button("Add"):
        query = """
        INSERT INTO transactions (transaction_date, type, category, amount, note)
        VALUES (%s, %s, %s, %s, %s)
        """
        values = (date, t_type, category, amount, note)

        cursor.execute(query, values)
        connection.commit()

        st.success("Transaction Added Successfully!")

# ---------------- VIEW TRANSACTIONS ----------------
elif menu == "View Transactions":
    st.subheader("All Transactions")

    cursor.execute("SELECT * FROM transactions")
    data = cursor.fetchall()

    df = pd.DataFrame(
        data,
        columns=["ID", "Date", "Type", "Category", "Amount", "Note"]
    )

    st.dataframe(df)

# ---------------- SUMMARY DASHBOARD ----------------
elif menu == "Summary":
    st.subheader("📊 Summary Dashboard")

    cursor.execute("SELECT SUM(amount) FROM transactions WHERE type='Income'")
    income = cursor.fetchone()[0] or 0

    cursor.execute("SELECT SUM(amount) FROM transactions WHERE type='Expense'")
    expense = cursor.fetchone()[0] or 0

    balance = income - expense

    st.write(f"💰 Total Income: ₹{income}")
    st.write(f"💸 Total Expense: ₹{expense}")
    st.write(f"📊 Balance: ₹{balance}")

    # Chart
    labels = ['Income', 'Expense']
    values = [income, expense]

    fig, ax = plt.subplots()
    ax.bar(labels, values)

    st.pyplot(fig)

# ---------------- DELETE TRANSACTION ----------------
elif menu == "Delete Transaction":
    st.subheader("Delete Transaction")

    del_id = st.number_input("Enter Transaction ID", min_value=1, step=1)

    if st.button("Delete"):
        cursor.execute("DELETE FROM transactions WHERE id=%s", (del_id,))
        connection.commit()
        st.success("Transaction Deleted Successfully!")

# ---------------- CLOSE CONNECTION ----------------
connection.close()