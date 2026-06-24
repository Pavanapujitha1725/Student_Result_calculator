import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="Student Result Calculator",
    page_icon="🎓",
    layout="centered"
)

# Title
st.title("🎓 Student Result Calculator")
st.write("Enter student details and marks to calculate results.")

# Student Details
name = st.text_input("Enter Student Name")

# Marks Input
sub1 = st.number_input("Enter Marks for Subject 1", min_value=0, max_value=100, step=1)
sub2 = st.number_input("Enter Marks for Subject 2", min_value=0, max_value=100, step=1)
sub3 = st.number_input("Enter Marks for Subject 3", min_value=0, max_value=100, step=1)

# Calculate Button
if st.button("Calculate Result"):

    total_marks = sub1 + sub2 + sub3
    average_marks = total_marks / 3
    percentage = (total_marks / 300) * 100

    # Grade Calculation
    if percentage >= 90:
        grade = "A+"
    elif percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 35:
        grade = "D"
    else:
        grade = "F"

    result = "PASS" if percentage >= 35 else "FAIL"

    # Display Results
    st.success("Result Calculated Successfully!")

    st.subheader("📋 Student Report Card")

    st.write(f"**Student Name:** {name}")
    st.write(f"**Total Marks:** {total_marks}/300")
    st.write(f"**Average Marks:** {average_marks:.2f}")
    st.write(f"**Percentage:** {percentage:.2f}%")
    st.write(f"**Grade:** {grade}")

    if result == "PASS":
        st.success(f"✅ Result: {result}")
    else:
        st.error(f"❌ Result: {result}")

    # Progress Bar
    st.subheader("Performance")
    st.progress(int(percentage))