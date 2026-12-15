
import streamlit as st
import pandas as pd
import plotly.express as px
import joblib


# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Maison Analytics",
    page_icon="🍒",
    layout="wide"
)


# ==================================================
# 2. COLORS
# ==================================================

CHERRY = "#8F263D"
BURGUNDY = "#642033"
DUSTY_ROSE = "#C77D91"
ROSE = "#D9A0AF"
BLUSH = "#EBCBD3"
CREAM = "#FCF8F5"

CHART_COLORS = [
    BURGUNDY,
    CHERRY,
    DUSTY_ROSE,
    ROSE,
    BLUSH
]


# ==================================================
# 3. CUSTOM DESIGN
# ==================================================

st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #FCF8F5;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #642033;
}

[data-testid="stSidebar"] * {
    color: white;
}

/* Main titles */
.main-title {
    color: #642033;
    font-size: 42px;
    font-weight: 800;
    letter-spacing: -1px;
}

.subtitle {
    color: #A47B85;
    font-size: 16px;
}

/* KPI cards */
.metric-card {
    background-color: #FFFFFF;
    padding: 22px;
    border-radius: 15px;
    border: 1px solid #E8C6D0;
    box-shadow: 0px 4px 12px rgba(100, 32, 51, 0.07);
    min-height: 105px;
}

.metric-label {
    color: #A47B85;
    font-size: 14px;
}

.metric-value {
    color: #8F263D;
    font-size: 28px;
    font-weight: bold;
}

/* Section titles */
h1, h2, h3 {
    color: #642033 !important;
}

/* Buttons */
.stButton > button {
    background-color: #8F263D;
    color: white;
    border-radius: 10px;
    border: none;
}

.stButton > button:hover {
    background-color: #642033;
    color: white;
}

/* File uploader */
[data-testid="stFileUploader"] {
    background-color: rgba(255,255,255,0.08);
    border-radius: 12px;
    padding: 8px;
}

/* Cherry text for uploaded filename and size */
[data-testid="stFileUploader"] section,
[data-testid="stFileUploader"] small,
[data-testid="stFileUploader"] span,
[data-testid="stFileUploader"] label {
    color: #8F263D !important;
}

[data-testid="stFileUploaderFileName"],
[data-testid="stFileUploaderFile"] span {
    color: #8F263D !important;
}

/* Upload success message */
[data-testid="stSidebar"] [data-testid="stAlert"] {
    background-color: #F5E4E8 !important;
    color: #8F263D !important;
}

[data-testid="stSidebar"] [data-testid="stAlert"] * {
    color: #8F263D !important;
}

/* Show customer data checkbox */
[data-testid="stSidebar"] [data-testid="stCheckbox"] label,
[data-testid="stSidebar"] [data-testid="stCheckbox"] label p {
    color: #8F263D !important;
}

/* Data table */
[data-testid="stDataFrame"] {
    border: 1px solid #E8C6D0;
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# 4. LOAD MODEL AND SCALER
# ==================================================

model = joblib.load("kmeans_model.pkl")
scaler = joblib.load("scaler.pkl")


# ==================================================
# 5. LOAD DEFAULT DATASET
# ==================================================

df = pd.read_csv("Mall_Customers.csv")


# ==================================================
# 6. SIDEBAR
# ==================================================

st.sidebar.markdown("# 🍒 Maison")
st.sidebar.markdown("### ANALYTICS")

st.sidebar.divider()

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Overview",
        "Customer Analysis",
        "Segmentation",
        "Prediction"
    ]
)

st.sidebar.divider()

st.sidebar.markdown("### 📂 Your Data")

uploaded_file = st.sidebar.file_uploader(
    "Upload your customer dataset",
    type=["csv"]
)

if uploaded_file is not None:
    try:
        df = pd.read_csv(uploaded_file)
        st.sidebar.success("Dataset uploaded successfully!")
    except Exception:
        st.sidebar.error("Unable to read this CSV file.")
        st.stop()

show_data = st.sidebar.checkbox("Show customer data")

st.sidebar.divider()

st.sidebar.caption("Customer Intelligence • 2026")


# ==================================================
# 7. CHECK DATASET COLUMNS
# ==================================================

required_columns = [
    "CustomerID",
    "Gender",
    "Age",
    "Annual Income (k$)",
    "Spending Score (1-100)"
]

missing_columns = [
    column for column in required_columns
    if column not in df.columns
]

if missing_columns:
    st.error(
        "Your dataset is missing these columns: "
        + ", ".join(missing_columns)
    )
    st.stop()


# ==================================================
# 8. CHART STYLE FUNCTION
# ==================================================

def style_chart(fig):

    fig.update_layout(
        template="plotly_white",
        paper_bgcolor=CREAM,
        plot_bgcolor=CREAM,
        font=dict(
            family="Arial",
            color=BURGUNDY,
            size=12
        ),
        title_font=dict(
            size=18,
            color=BURGUNDY
        ),
        margin=dict(l=30, r=30, t=60, b=30)
    )

    return fig


# ==================================================
# 9. HEADER
# ==================================================

st.markdown(
    '<div class="main-title">Maison Analytics 🍒</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Discover the stories behind your customers.'
    '</div>',
    unsafe_allow_html=True
)

st.write("")


# ==================================================
# 10. OVERVIEW PAGE
# ==================================================

if page == "Overview":

    st.divider()

    st.subheader("Business Overview")

    total_customers = len(df)
    average_age = df["Age"].mean()
    average_income = df["Annual Income (k$)"].mean()
    average_spending = df["Spending Score (1-100)"].mean()

    col1, col2, col3, col4 = st.columns(4)

    metrics = [
        (col1, "👥 Total Customers", total_customers),
        (col2, "♡ Average Age", f"{average_age:.1f}"),
        (col3, "✧ Annual Income", f"{average_income:.1f} k$"),
        (col4, "♧ Spending Score", f"{average_spending:.1f}/100")
    ]

    for col, label, value in metrics:

        with col:

            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">{label}</div>
                <div class="metric-value">{value}</div>
            </div>
            """, unsafe_allow_html=True)

    st.write("")

    st.subheader("Welcome to Maison Analytics")

    st.write(
        "Your customer intelligence platform helps you "
        "understand customer behavior, discover customer groups "
        "and make data-driven decisions."
    )

    st.info(
        "Use the sidebar to explore customer analysis, "
        "segmentation and customer predictions."
    )


# ==================================================
# 11. CUSTOMER ANALYSIS PAGE
# ==================================================

elif page == "Customer Analysis":

    st.title("Customer Analysis 🍒")

    st.write(
        "Explore customer demographics, income and spending habits."
    )

    # AGE DISTRIBUTION

    st.subheader("Age Distribution")

    fig1 = px.histogram(
        df,
        x="Age",
        nbins=20,
        color_discrete_sequence=[CHERRY],
        title="Distribution of Customer Ages"
    )

    fig1.update_layout(
        xaxis_title="Age",
        yaxis_title="Number of Customers"
    )

    st.plotly_chart(
        style_chart(fig1),
        use_container_width=True
    )

    # GENDER DONUT AND INCOME SCATTER

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Gender Distribution")

        gender_counts = (
            df["Gender"]
            .value_counts()
            .reset_index()
        )

        gender_counts.columns = ["Gender", "Customers"]

        fig2 = px.pie(
            gender_counts,
            names="Gender",
            values="Customers",
            hole=0.65,
            color_discrete_sequence=[
                CHERRY,
                DUSTY_ROSE
            ],
            title="Customers by Gender"
        )

        fig2.update_traces(
            textposition="inside",
            textinfo="percent+label",
            marker=dict(
                line=dict(color=CREAM, width=3)
            )
        )

        st.plotly_chart(
            style_chart(fig2),
            use_container_width=True
        )

    with col2:

        st.subheader("Income vs Spending")

        fig3 = px.scatter(
            df,
            x="Annual Income (k$)",
            y="Spending Score (1-100)",
            color="Gender",
            color_discrete_sequence=[
                CHERRY,
                DUSTY_ROSE
            ],
            hover_data=["Age"],
            title="Customer Spending Behavior"
        )

        st.plotly_chart(
            style_chart(fig3),
            use_container_width=True
        )

    # LINE CHART

    st.subheader("Income and Spending Trends")

    df_line = df.copy()

    df_line["Income Group"] = pd.qcut(
        df_line["Annual Income (k$)"],
        q=5,
        duplicates="drop"
    )

    line_data = (
        df_line.groupby("Income Group", observed=False)
        .agg({
            "Annual Income (k$)": "mean",
            "Spending Score (1-100)": "mean"
        })
        .dropna()
        .reset_index()
    )

    fig4 = px.line(
        line_data,
        x="Annual Income (k$)",
        y="Spending Score (1-100)",
        markers=True,
        color_discrete_sequence=[CHERRY],
        title="Average Spending Score by Income Group"
    )

    fig4.update_traces(
        line=dict(width=4),
        marker=dict(
            size=11,
            color=DUSTY_ROSE,
            line=dict(color=BURGUNDY, width=1)
        )
    )

    st.plotly_chart(
        style_chart(fig4),
        use_container_width=True
    )

    # BOX PLOT

    st.subheader("Spending Score by Gender")

    fig5 = px.box(
        df,
        x="Gender",
        y="Spending Score (1-100)",
        color="Gender",
        color_discrete_sequence=[
            CHERRY,
            DUSTY_ROSE
        ],
        title="Spending Score Comparison"
    )

    st.plotly_chart(
        style_chart(fig5),
        use_container_width=True
    )


# ==================================================
# 12. SEGMENTATION PAGE
# ==================================================

elif page == "Segmentation":

    st.title("Customer Segmentation 🍒")

    st.write(
        "Discover customer groups using our K-Means machine learning model."
    )

    features = df[
        [
            "Annual Income (k$)",
            "Spending Score (1-100)"
        ]
    ]

    scaled_features = scaler.transform(features)

    df_segments = df.copy()

    predictions = model.predict(scaled_features)

    df_segments["Cluster"] = [
        f"Cluster {int(label) + 1}"
        for label in predictions
    ]

    # SCATTER PLOT

    st.subheader("Customer Segmentation Map")

    fig1 = px.scatter(
        df_segments,
        x="Annual Income (k$)",
        y="Spending Score (1-100)",
        color="Cluster",
        color_discrete_sequence=CHART_COLORS,
        hover_data=["Age", "Gender"],
        title="Five Customer Segments"
    )

    fig1.update_traces(
        marker=dict(size=10, opacity=0.85)
    )

    st.plotly_chart(
        style_chart(fig1),
        use_container_width=True
    )

    # DONUT CHART

    st.subheader("Customer Distribution")

    cluster_counts = (
        df_segments["Cluster"]
        .value_counts()
        .reset_index()
    )

    cluster_counts.columns = [
        "Cluster",
        "Customers"
    ]

    fig2 = px.pie(
        cluster_counts,
        names="Cluster",
        values="Customers",
        hole=0.65,
        color="Cluster",
        color_discrete_sequence=CHART_COLORS,
        title="Distribution Across Customer Groups"
    )

    fig2.update_traces(
        textposition="inside",
        textinfo="percent+label",
        marker=dict(
            line=dict(color=CREAM, width=3)
        )
    )

    st.plotly_chart(
        style_chart(fig2),
        use_container_width=True
    )

    # BAR CHARTS

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Customers per Cluster")

        fig3 = px.bar(
            cluster_counts,
            x="Cluster",
            y="Customers",
            color="Cluster",
            color_discrete_sequence=CHART_COLORS,
            title="Customer Group Sizes"
        )

        fig3.update_layout(showlegend=False)

        st.plotly_chart(
            style_chart(fig3),
            use_container_width=True
        )

    with col2:

        st.subheader("Average Income per Cluster")

        cluster_means = (
            df_segments.groupby("Cluster")[
                "Annual Income (k$)"
            ]
            .mean()
            .reset_index()
        )

        fig4 = px.bar(
            cluster_means,
            x="Cluster",
            y="Annual Income (k$)",
            color="Cluster",
            color_discrete_sequence=CHART_COLORS,
            title="Average Annual Income"
        )

        fig4.update_layout(showlegend=False)

        st.plotly_chart(
            style_chart(fig4),
            use_container_width=True
        )

    # LINE CHART

    st.subheader("Spending Trends by Customer Group")

    df_segments_line = df_segments.copy()

    df_segments_line["Income Group"] = pd.qcut(
        df_segments_line["Annual Income (k$)"],
        q=5,
        duplicates="drop"
    )

    segment_line_data = (
        df_segments_line.groupby(
            ["Income Group", "Cluster"],
            observed=False
        )
        .agg({
            "Annual Income (k$)": "mean",
            "Spending Score (1-100)": "mean"
        })
        .dropna()
        .reset_index()
    )

    fig5 = px.line(
        segment_line_data,
        x="Annual Income (k$)",
        y="Spending Score (1-100)",
        color="Cluster",
        markers=True,
        color_discrete_sequence=CHART_COLORS,
        title="Average Spending Score Across Income Groups"
    )

    fig5.update_traces(
        line=dict(width=3),
        marker=dict(size=8)
    )

    st.plotly_chart(
        style_chart(fig5),
        use_container_width=True
    )

    # CUSTOMER SEGMENT TABLE

    st.subheader("Customer Segments Database")

    st.dataframe(
        df_segments,
        use_container_width=True,
        hide_index=True
    )


# ==================================================
# 13. PREDICTION PAGE
# ==================================================

elif page == "Prediction":

    st.title("Customer Prediction 🍒")

    st.write(
        "Enter a customer's information to predict their customer segment."
    )

    st.subheader("Customer Information")

    col1, col2 = st.columns(2)

    with col1:

        income = st.number_input(
            "Annual Income (k$)",
            min_value=0.0,
            max_value=300.0,
            value=60.0,
            step=1.0
        )

    with col2:

        spending = st.slider(
            "Spending Score",
            min_value=1,
            max_value=100,
            value=50
        )

    st.write("")

    if st.button("Predict Customer Segment", use_container_width=True):

        customer_data = pd.DataFrame(
            [[income, spending]],
            columns=[
                "Annual Income (k$)",
                "Spending Score (1-100)"
            ]
        )

        scaled_customer = scaler.transform(customer_data)

        prediction = model.predict(scaled_customer)[0]

        cluster_name = f"Cluster {int(prediction) + 1}"

        st.success("Prediction completed successfully!")

        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Predicted Customer Group</div>
            <div class="metric-value">{cluster_name} 🍒</div>
        </div>
        """, unsafe_allow_html=True)

        st.write("")

        st.info(
            f"The customer belongs to {cluster_name} "
            "according to the trained K-Means model."
        )


# ==================================================
# 14. CUSTOMER DATABASE DISPLAY
# ==================================================

if show_data:

    st.divider()

    st.subheader("Complete Customer Database 🍒")

    st.caption(
        f"Showing {len(df)} customer records."
    )

    styled_df = (
        df.style
        .set_properties(**{
            "background-color": "#F5E4E8",
            "color": "#642033",
            "border-color": "#E8C6D0"
        })
        .set_table_styles([
            {
                "selector": "th",
                "props": [
                    ("background-color", "#642033"),
                    ("color", "white"),
                    ("font-weight", "bold")
                ]
            }
        ])
    )

    st.dataframe(
        styled_df,
        use_container_width=True,
        hide_index=True
    )


# ==================================================
# 15. FOOTER
# ==================================================

st.write("")
st.divider()

st.markdown(
    "<center style='color:#A47B85;'>"
    "🍒 Maison Analytics | Customer Intelligence Dashboard"
    "</center>",
    unsafe_allow_html=True
)
