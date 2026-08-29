import streamlit as st

# Page title
st.title("🎓 Student Grade Manager")

# Student details
name = st.text_input("Enter Student Name")

mark = st.number_input(
    "Enter Mark",
    min_value=0,
    max_value=100,
    step=1
)

# Grade calculation
if mark >= 90:
    grade = "A+"
elif mark >= 80:
    grade = "A"
elif mark >= 70:
    grade = "B"
elif mark >= 60:
    grade = "C"
elif mark >= 50:
    grade = "D"
elif mark >= 40:
    grade = "E"
else:
    grade = "F"

# Button
if st.button("Calculate Grade"):

    if name == "":
        st.warning("Please enter student name")

    else:
        st.success("Grade calculated successfully!")

        st.write("### 📋 Student Result")
        st.write("Student Name:", name)
        st.write("Mark:", mark)
        st.write("Grade:", grade)

        if mark >= 40:
            st.write("Status: ✅ Pass")
        else:
            st.write("Status: ❌ Fail")