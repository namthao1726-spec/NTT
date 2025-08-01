import streamlit as st
import pandas as pd

# Input fields for user data
first_name = st.text_input("Enter First Name", "")
middle_name = st.text_input("Enter Middle Name", "")
last_name = st.text_input("Enter Last Name", "")

# Button to add data to table
if st.button("Add to Table"):
    data = {
        "First Name": [first_name],
        "Middle Name": [middle_name],
        "Last Name": [last_name]
    }
    df = pd.DataFrame(data)
    st.title("User Input Table")
    st.table(df)
else:
    # Show default table
    data = {
        "First Name": ["Thao"],
        "Middle Name": [""],
        "Last Name": ["Suti"]
    }
    df = pd.DataFrame(data)
    st.title("Simple Table Example")
    st.table(df)
