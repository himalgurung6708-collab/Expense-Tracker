
import streamlit as st
import json


def save_expenses(expenses):
    with open("expenses.json", "w") as file:
        json.dump(expenses, file)


def load_expenses():
    try:
        with open("expenses.json", "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

st.title("Personal Expense Tracker")
st.write("Welcome to your expense dashboard!")


expenses = load_expenses()


st.header("Add New Expense")

title = st.text_input("Enter an expense:")
amount = st.number_input("Enter the amount:", min_value=0.0)

if st.button("Add Expense"):
    if title.strip() and amount > 0:
        new_expense = {
            "title": title,
            "amount": amount
        }

        expenses.append(new_expense)
        save_expenses(expenses)

        st.success("Expense added!")
        st.rerun()
    else:
        st.warning("Please enter a title and an amount greater than zero.")


st.header("My Expenses")

if not expenses:
    st.info("No expenses added yet.")
else:
    for expense in expenses:
        st.subheader(expense["title"])
        st.write(f"Amount: Rs. {expense['amount']}")
