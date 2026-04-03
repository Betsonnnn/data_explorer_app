import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Title
st.title("📊 Data Explorer App")

# Upload CSV
uploaded_file = st.file_uploader("Upload your CSV file", type=["csv"])

if uploaded_file is not None:
    # Read dataset
    df = pd.read_csv(uploaded_file)
    
    st.write("### 📄 Dataset Preview")
    st.write(df.head())

    # Select numeric column
    numeric_columns = df.select_dtypes(include=['number']).columns.tolist()
    
    if numeric_columns:
        column = st.selectbox("Select a numeric column", numeric_columns)

        data = df[column]

        # Statistics
        st.write("### 📈 Statistics")
        st.write(f"Mean: {data.mean():.2f}")
        st.write(f"Median: {data.median():.2f}")
        st.write(f"Standard Deviation: {data.std():.2f}")
        st.write(f"Minimum: {data.min()}")
        st.write(f"Maximum: {data.max()}")

        # Histogram
        st.write("### 📊 Histogram")
        fig, ax = plt.subplots()
        ax.hist(data, bins=20)
        ax.set_title(f"Distribution of {column}")
        ax.set_xlabel(column)
        ax.set_ylabel("Frequency")
        st.pyplot(fig)

        # Insight section
        st.write("### 🧠 Insights")
        if data.mean() > data.median():
            st.write("Data is right-skewed (positive skew).")
        elif data.mean() < data.median():
            st.write("Data is left-skewed (negative skew).")
        else:
            st.write("Data is symmetric.")

    else:
        st.warning("No numeric columns found in dataset.")