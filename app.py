import streamlit as st
import requests
BASE_URL ="https://course-management-system-zdj5.onrender.com"
st.title("course management system batch 545_B & 545_B :heart:")
menu=st.sidebar.selectbox(
    "choose an operation",
    ["view courses","Add Course","update course","Delete Course"]
)
if menu =="view courses":
    st.header("Available courses")

    response=requests.get(f"{BASE_URL}/courses")

    if response.status_code == 200:
        data=response.json()
        st.write(data["courses"])
    else:
        st.error("unable to fetch courses.")
elif menu =="Add Course":
    st.header("Add a course")

    course=st.text_input("course Name")

    if st.button("Add"):
        response= requests.post(f"{BASE_URL}/add_course/{course}")

        if response.status_code ==200:
            st.success(response.json()["message"])
        else:
            st.error("Failed to Add course.")
elif menu == "update course":
    st.header("Update a course")

    old_course =st.text_input("old course Name")
    new_course =st.text_input("New course Name")

    if st.button("Update"):
        response = requests.put(
            f"{BASE_URL}/update_course/{old_course}/{new_course}"
            )

        if response.status_code == 200:
            st.success(response.json()["message"])
        else:
            st.error("Failed to update course.")
elif menu == "Delete Course":
    st.header("Delete a Course")

    course = st.text_input("Course Name")

    if st.button("Delete"):
        response = requests.delete(
            f"{BASE_URL}/delete_course/{course}"
        )

        if response.status_code == 200:
            st.success(response.json()["message"])
        else:
            st.error("Failed to delete course.")