import streamlit as st
import requests
import pandas as pd

st.title("Employee Biodata System")

st.header("Add Biodata")

name = st.text_input("Name")
role = st.text_input("Role")
dob = st.date_input("DOB")
number = st.number_input("Number")


if st.button("Add Biodata"):
    response = requests.post(
        "http://127.0.0.1:8000/biodata",
        params={
            "name": name,
            "role": role,
            "dob": str(dob),
            "number": int(number)
        }
    )

    if response.status_code == 200:
        st.success("Biodata Added Successfully")

    elif response.status_code == 400:
        st.error(response.json()["detail"])

    else:
        st.error("Something went wrong")



if st.button("Show Biodata"):
    response = requests.get("http://127.0.0.1:8000/biodata")
    st.dataframe(pd.DataFrame(response.json()))

st.header("Search Employee")

search = st.text_input("Enter name, role, dob or number")

if st.button("Search"):
    response = requests.get("http://127.0.0.1:8000/biodata")
    data = response.json()

    results = []

    for emp in data:
        if (
            search.lower() in emp["name"].lower()
            or search.lower() in emp["role"].lower()
            or search in str(emp["dob"])
            or search in str(emp["number"])
        ):
            results.append(emp)

    if results:
        st.success(f"{len(results)} result(s) found")
        st.dataframe(pd.DataFrame(results))
    else:
        st.error("No employee found")