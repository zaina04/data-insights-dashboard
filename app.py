import streamlit as st
import pandas as pd
from io import BytesIO
from pandas.errors import EmptyDataError, ParserError

st.set_page_config(
    page_title="Data Insights Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("Data Insights Dashboard")
st.write("Upload a CSV file to explore and understand your data.")

uploaded_file = st.file_uploader(
    "Upload a CSV file",
    type="csv"
)

if uploaded_file is not None:
    file_bytes = uploaded_file.getvalue()

    try:
        try:
            df = pd.read_csv(BytesIO(file_bytes), encoding="utf-8")
        except UnicodeDecodeError:
            df = pd.read_csv(BytesIO(file_bytes), encoding="latin-1")

    except EmptyDataError:
        st.error("This CSV file is empty.")
        st.stop()

    except ParserError:
        st.error("This CSV file could not be read correctly.")
        st.stop()

    df = df.loc[:, ~df.columns.str.contains("^Unnamed")]

    st.success("CSV uploaded successfully!")

    st.subheader("Data Preview")
    st.dataframe(df.head())

    st.subheader("Dataset Overview")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Rows", df.shape[0])

    with col2:
        st.metric("Columns", df.shape[1])

    with col3:
        st.metric("Missing Values", int(df.isnull().sum().sum()))

    with col4:
        st.metric("Duplicates", int(df.duplicated().sum()))

    with st.expander("Detailed Data Analysis"):

        st.subheader("Column Information")

        column_info = pd.DataFrame({
            "Column": df.columns,
            "Data Type": df.dtypes.astype(str).values
        })

        st.dataframe(column_info, use_container_width=True) 

        st.subheader("Missing Values")

        missing_values = df.isnull().sum()

        missing_df = pd.DataFrame({
            "Column": missing_values.index,
            "Missing Values": missing_values.values
        })

        st.dataframe(missing_df, use_container_width=True)

        st.subheader("Data Quality")

        duplicate_count = df.duplicated().sum()

        st.write(f"Duplicate rows: **{duplicate_count}**")

        if duplicate_count == 0:
            st.success("No duplicate rows detected.")
        else:
            st.warning(f"{duplicate_count} duplicate rows detected.")

        st.subheader("Summary Statistics")

        numeric_df = df.select_dtypes(include="number")

        if not numeric_df.empty:
            st.dataframe(numeric_df.describe(), use_container_width=True)
        else:
            st.info("No numerical columns found in this dataset.")

        categorical_columns = [
            col for col in df.select_dtypes(exclude="number").columns
            if df[col].nunique() <= 20
        ]
        numerical_columns = df.select_dtypes(include="number").columns.tolist()

        st.subheader("Detected Column Types")

        st.write("Numerical columns:", numerical_columns)
        st.write("Categorical columns:", categorical_columns)

        st.divider()
        st.header("Visual Analysis")

        st.subheader("Histogram")

        if numerical_columns:
            selected_numeric = st.selectbox(
                "Choose a numerical column",
                numerical_columns
            )

            hist_data = pd.cut(
                df[selected_numeric],
                bins=10
            ).value_counts().sort_index()

            hist_df = pd.DataFrame({
                "Range": hist_data.index.astype(str),
                "Count": hist_data.values
            })

            st.bar_chart(
                hist_df,
                x="Range",
                y="Count"
            )
        else:
            st.info("No numerical columns available for visualisation.")

        st.subheader("Category Distribution")

        if categorical_columns:
            selected_category = st.selectbox(
                "Choose a categorical column",
                categorical_columns
            )

            category_counts = df[selected_category].value_counts()

            st.bar_chart(category_counts)
        else:
            st.info("No categorical columns available for visualisation.")

        st.subheader("Relationship Between Variables")

        if len(numerical_columns) >= 2:
            x_column = st.selectbox(
                "Choose X-axis",
                numerical_columns,
                key="scatter_x"
            )

            y_column = st.selectbox(
                "Choose Y-axis",
                numerical_columns,
                index=1,
                key="scatter_y"
            )

            st.scatter_chart(
                df,
                x=x_column,
                y=y_column
            )
        else:
            st.info("At least two numerical columns are required.")

        st.subheader("Correlation Analysis")

        if len(numerical_columns) >= 2:
            correlation_matrix = df[numerical_columns].corr()

            st.dataframe(
                correlation_matrix.round(2),
                use_container_width=True
            )
        else:
            st.info("At least two numerical columns are required for correlation analysis.")

        correlation_pairs = correlation_matrix.unstack()

        correlation_pairs = correlation_pairs[
            correlation_pairs.index.get_level_values(0) !=
            correlation_pairs.index.get_level_values(1)
        ]

        strongest_pair = correlation_pairs.abs().idxmax()
        strongest_value = correlation_matrix.loc[
            strongest_pair[0],
            strongest_pair[1]
        ]

        st.write(
            f"Strongest correlation: **{strongest_pair[0]}** and "
            f"**{strongest_pair[1]}** ({strongest_value:.2f})"
        )

    st.subheader("Key Insights")

    # Strongest relationship
    direction = "positive" if strongest_value > 0 else "negative"

    st.write(
        f"• **Strongest relationship:** {strongest_pair[0]} and "
        f"{strongest_pair[1]} have a {direction} correlation of "
        f"{strongest_value:.2f}."
    )

    # Missing data
    total_missing = df.isnull().sum().sum()

    if total_missing == 0:
        st.write("• **Data completeness:** No missing values detected.")
    else:
        st.write(f"• **Data completeness:** {total_missing} missing values detected.")

    # Duplicates
    duplicate_count = df.duplicated().sum()

    if duplicate_count == 0:
        st.write("• **Duplicates:** No duplicate rows detected.")
    else:
        st.write(f"• **Duplicates:** {duplicate_count} duplicate rows detected.")

    if numerical_columns:
        means = df[numerical_columns].mean()
        highest_mean_column = means.idxmax()
        highest_mean_value = means.max()

        st.write(
            f"• **Highest average numerical value:** "
            f"{highest_mean_column} with an average of "
            f"{highest_mean_value:.2f}."
    )