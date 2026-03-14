import streamlit as st
import json
import os
from datetime import datetime

DATA_FILE = "complaints.json"
UPLOAD_DIR = "uploads"

os.makedirs(UPLOAD_DIR, exist_ok=True)

def load_complaints():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []

def save_complaints(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

def categorize_complaint(text):
    text = text.lower()

    if "garbage" in text or "trash" in text:
        return "Sanitation"
    elif "pothole" in text or "road" in text:
        return "Road Damage"
    elif "water" in text:
        return "Water Supply"
    elif "electric" in text or "light" in text:
        return "Electricity"
    elif "crime" in text or "safety" in text or "theft" in text or "suspicious" in text :
        return "Public Safety"
    elif "bribe" in text or "corruption" in text:
        return "Corruption"

    return "Other"


def detect_priority(text):
    text = text.lower()

    if "accident" in text or "danger" in text or "crime" in text:
        return "High"
    elif "pothole" in text or "water" in text:
        return "Medium"

    return "Low"

  

st.title("Civic Complaint Management System")

menu = st.sidebar.selectbox(
    "Menu",
    ["Submit Complaint", "View Dashboard"]
)

if menu == "Submit Complaint":

    st.header("Submit a Complaint")
    st.subheader("Sustainable Development Goals Impact")

    st.write("SDG 16 – Peace, Justice and Strong Institutions")
    st.write("SDG 11 – Sustainable Cities and Communities")
    st.write("SDG 9 – Industry, Innovation and Infrastructure")

    description = st.text_area("Complaint Description")

    image = st.file_uploader("Upload Image (Optional)", type=["png","jpg","jpeg"])

    if st.button("Submit"):

        if description.strip() == "":
            st.warning("Please enter a complaint description.")
        else:

            category = categorize_complaint(description)
            priority = detect_priority(description)

            image_path = None

            if image:
                image_path = os.path.join(UPLOAD_DIR, image.name)
                with open(image_path, "wb") as f:
                    f.write(image.getbuffer())

            complaint = {
                "description": description,
                "category": category,
                "priority": priority,
                "timestamp": str(datetime.now()),
                "status": "Pending",
                "image": image_path
            }

            data = load_complaints()
            data.append(complaint)
            save_complaints(data)

            st.success("Complaint submitted successfully!")

if menu == "View Dashboard":

    st.header("Complaint Dashboard")
    st.caption("AI-powered civic complaint analytics for smarter governance")
    data = load_complaints()

    if len(data) == 0:
        st.info("No complaints yet.")
    else:
        import pandas as pd
        import matplotlib.pyplot as plt

        df = pd.DataFrame(data)

        # ---- TOP METRICS ----
        col1, col2 = st.columns(2)

        with col1:
            st.metric("Total Complaints", len(data))

        with col2:
            high_priority = sum(1 for c in data if c.get("priority") == "High")
            st.metric("High Priority Issues", high_priority)
            pending = sum(1 for c in data if c.get("status") == "Pending")
            resolved = sum(1 for c in data if c.get("status") == "Resolved")

            st.write("Pending Issues:", pending)
            st.write("Resolved Issues:", resolved)

        # ---- CHARTS SIDE BY SIDE ----
        col3, col4 = st.columns(2)

        category_counts = df["category"].value_counts()

        with col3:
            st.subheader("Complaints by Category")
            st.bar_chart(category_counts)

        with col4:
            st.subheader("Complaint Distribution")
            fig, ax = plt.subplots()
            ax.pie(category_counts, labels=category_counts.index, autopct='%1.1f%%')
            ax.set_title("Distribution")
            st.pyplot(fig)

        # ---- TABLE ----
        st.subheader("Complaint Data Table")
        st.dataframe(df)