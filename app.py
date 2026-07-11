import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.figure_factory as ff

st.set_page_config(
    page_title="Advanced Data Analyzer",
    page_icon="📊",
    layout="wide"
)
st.sidebar.title("📂 Navigation")

st.sidebar.info("""
Advanced Data Analysis Dashboard

Features:
- Upload Dataset
- Statistical Analysis
- Data Cleaning
- Visualization
- Correlation
- Download Data
""")

st.title("📊 Advanced Data Analysis Dashboard")
st.markdown("### Upload, Clean, Analyze and Visualize Your Dataset")
st.divider()

st.write("Upload your dataset below.")

uploaded_file = st.file_uploader(
    "Choose a dataset",
    type=["csv", "xlsx", "json"]
)

if uploaded_file is not None:

    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)

    elif uploaded_file.name.endswith(".xlsx"):
        df = pd.read_excel(uploaded_file)

    else:
        df = pd.read_json(uploaded_file)

    st.success("✅ Dataset Loaded Successfully!")

    st.subheader("Dataset Preview")

    st.dataframe(df)
    st.subheader("Dataset Information")

    col1, col2 = st.columns(2)

    with col1:
     st.metric("Rows", df.shape[0])

    with col2:
     st.metric("Columns", df.shape[1])
    st.subheader("📋 Column Names")
    st.write(df.columns.tolist())
    st.subheader("🔠 Data Types")
    st.dataframe(df.dtypes.reset_index().rename(
        columns={"index": "Column", 0: "Data Type"}
    ))
    st.subheader("❗ Missing Values")
    missing = df.isnull().sum().reset_index()
    missing.columns = ["Column", "Missing Values"]

    st.dataframe(missing)
    st.subheader("📊 Statistical Summary")
    st.dataframe(df.describe(include="all"))

    st.subheader("📈 Data Visualization")

    numeric_columns = df.select_dtypes(include="number").columns

    if len(numeric_columns) > 0:

        chart_type = st.selectbox(
            "Select Chart Type",
            ["Histogram", "Box Plot", "Bar Chart", "Line Chart", "Scatter Plot"]
        )

        x = st.selectbox("Select X-axis", numeric_columns)

        if chart_type == "Histogram":
            fig = px.histogram(df, x=x)

        elif chart_type == "Box Plot":
            fig = px.box(df, y=x)

        elif chart_type == "Bar Chart":
            fig = px.bar(df, x=x)

        elif chart_type == "Line Chart":
            fig = px.line(df, y=x)

        elif chart_type == "Scatter Plot":
            y = st.selectbox("Select Y-axis", numeric_columns)
            fig = px.scatter(df, x=x, y=y)

        st.plotly_chart(fig, use_container_width=True)
        st.subheader("🧹 Data Cleaning")
    cleaning_option = st.selectbox(
        "Choose a Cleaning Method",
        [
            "Do Nothing",
            "Remove Duplicates",
            "Drop Missing Values",
            "Fill Missing Values with 0"
        ]
    )

    if st.button("Process Data"):

        cleaned_df = df.copy()

        if cleaning_option == "Remove Duplicates":
            cleaned_df = cleaned_df.drop_duplicates()

        elif cleaning_option == "Drop Missing Values":
            cleaned_df = cleaned_df.dropna()

        elif cleaning_option == "Fill Missing Values with 0":
            cleaned_df = cleaned_df.fillna(0)

        st.success("✅ Data Processed Successfully!")

        st.subheader("Cleaned Dataset")

        st.dataframe(cleaned_df)

        csv = cleaned_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="⬇ Download Cleaned Dataset",
            data=csv,
            file_name="cleaned_dataset.csv",
            mime="text/csv"
        )
        st.subheader("🔥 Correlation Heatmap")

    numeric_df = df.select_dtypes(include="number")

    if numeric_df.shape[1] >= 2:

        corr = numeric_df.corr()

        fig = px.imshow(
            corr,
            text_auto=True,
            color_continuous_scale="RdBu_r",
            title="Correlation Matrix"
        )

        st.plotly_chart(fig, use_container_width=True)

    else:
        st.info("At least two numeric columns are required to create a correlation heatmap.")
        st.subheader("🔍 Search Dataset")

    search = st.text_input("Search any value")

    if search:

        result = df[df.astype(str).apply(
            lambda row: row.str.contains(search, case=False).any(),
            axis=1
        )]

        st.dataframe(result)
        st.subheader("⬇ Download Original Dataset")

    original_csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "Download Original Dataset",
        original_csv,
        "dataset.csv",
        "text/csv"
    )