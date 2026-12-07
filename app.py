import streamlit as st
import pandas as pd
from database import initialize_database, get_connection
from book_management import add_book
from member_management import add_member
from loan_due_date import issue_book, return_book

st.set_page_config(page_title="Library Management System", layout="wide")
initialize_database()

st.title("📚 Library Management System")

col1, col2, col3 = st.columns(3)

# 1. Add Book
with col1:
    st.subheader("Add Book")
    with st.form("add_book_form", clear_on_submit=True):
        title = st.text_input("Title")
        author = st.text_input("Author")
        isbn = st.text_input("ISBN")
        copies = st.number_input("Copies", min_value=1, step=1)
        if st.form_submit_button("Add Book") and title and author and isbn:
            add_book(title, author, isbn, int(copies))
            st.success(f"Added '{title}'")

# 2. Register Member
with col2:
    st.subheader("Register Member")
    with st.form("add_member_form", clear_on_submit=True):
        name = st.text_input("Full Name")
        email = st.text_input("Email")
        if st.form_submit_button("Register Member") and name and email:
            add_member(name, email)
            st.success(f"Registered '{name}'")

# 3. Issue / Return Book
with col3:
    st.subheader("Issue Book")
    with st.form("issue_form", clear_on_submit=True):
        book_id = st.number_input("Book ID", min_value=1, step=1)
        member_id = st.number_input("Member ID", min_value=1, step=1)
        if st.form_submit_button("Issue Loan"):
            issue_book(int(book_id), int(member_id))
            st.info("Processed issue request.")

    st.subheader("Return Book")
    with st.form("return_form", clear_on_submit=True):
        loan_id = st.number_input("Loan ID", min_value=1, step=1)
        if st.form_submit_button("Return Loan"):
            return_book(int(loan_id))
            st.info("Processed return request.")

st.divider()

# Display Tables
with get_connection() as conn:
    books = pd.read_sql_query("SELECT * FROM books", conn)
    members = pd.read_sql_query("SELECT * FROM members", conn)
    loans = pd.read_sql_query("SELECT * FROM loans", conn)

st.subheader("Books Catalog")
st.dataframe(books, use_container_width=True, hide_index=True)

st.subheader("Members")
st.dataframe(members, use_container_width=True, hide_index=True)

st.subheader("Active & Past Loans")
st.dataframe(loans, use_container_width=True, hide_index=True)
