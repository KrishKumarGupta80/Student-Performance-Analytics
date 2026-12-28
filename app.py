import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="Student Analytics Pro",
    page_icon="🎓",
    layout="wide"
)

# ---------- PREMIUM DARK THEME ----------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg,#080d1b,#11172b,#080d1b);
    color: #f1f5f9;
}
[data-testid="stSidebar"] {
    background: #0c1224;
    border-right: 1px solid #252e4b;
}
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}
h1 {
    color: #c4b5fd !important;
    font-size: 2.5rem !important;
    font-weight: 800 !important;
}
h2,h3 {
    color: #e2e8f0 !important;
}
[data-testid="stMetric"] {
    background: linear-gradient(145deg,#171f38,#10172b);
    border: 1px solid #343f63;
    padding: 22px;
    border-radius: 18px;
    box-shadow: 0 5px 20px #00000030;
}
[data-testid="stMetricLabel"] {
    color: #a5b4fc !important;
}
[data-testid="stMetricValue"] {
    color: #ffffff !important;
}
div[data-testid="stPlotlyChart"] {
    background: #11182b;
    border: 1px solid #273453;
    border-radius: 16px;
    padding: 10px;
}
.stButton button {
    background: linear-gradient(90deg,#7c3aed,#4f46e5);
    color: white;
    border-radius: 10px;
    border: none;
}
</style>
""", unsafe_allow_html=True)

# ---------- DATA ----------
@st.cache_data
def load_data():
    return pd.read_csv("cleaned_student_data.csv")

df = load_data()

# ---------- SIDEBAR ----------
st.sidebar.markdown("# 🎓 STUDENT")
st.sidebar.markdown("### ANALYTICS PRO")
st.sidebar.caption("Academic Intelligence Dashboard")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "NAVIGATION",
    ["Overview", "Subject Analytics", "Attendance Insights", "Student Explorer"]
)

st.sidebar.markdown("---")
st.sidebar.markdown("### PROJECT")
st.sidebar.info("Data Visualization with Python\n\n1BCSL307D | SJCIT")

# ---------- HEADER ----------
st.markdown("# 🎓 Student Performance Analytics")
st.markdown(
    "### Academic Intelligence & Performance Monitoring"
)
st.caption("Interactive analytics dashboard | Python • Pandas • Plotly")
st.markdown("---")

# ---------- FILTERS ----------
with st.expander("🔎 Dashboard Filters", expanded=False):
    gender_filter = st.multiselect(
        "Gender",
        options=df["gender"].unique(),
        default=list(df["gender"].unique())
    )

    min_attendance, max_attendance = st.slider(
        "Attendance Range (%)",
        0.0, 100.0, (0.0, 100.0)
    )

filtered = df[
    (df["gender"].isin(gender_filter))
    & (df["attendance_percent"].between(
        min_attendance, max_attendance
    ))
]

# ---------- KPI CARDS ----------
c1, c2, c3, c4 = st.columns(4)

c1.metric("👥 TOTAL STUDENTS", len(filtered))
c2.metric("🎯 AVERAGE SCORE", f"{filtered['average_exam_score'].mean():.2f}")
c3.metric("📊 ATTENDANCE", f"{filtered['attendance_percent'].mean():.1f}%")
c4.metric("📚 STUDY HOURS", f"{filtered['study_hours_weekly'].mean():.1f}")

st.markdown("---")

# ---------- OVERVIEW ----------
if page == "Overview":

    left, right = st.columns(2)

    with left:
        st.subheader("🏆 Performance Distribution")

        counts = filtered["performance"].value_counts().reset_index()
        counts.columns = ["Performance", "Students"]

        fig = px.pie(
            counts,
            names="Performance",
            values="Students",
            hole=0.58,
            color="Performance",
            color_discrete_sequence=["#8b5cf6", "#22d3ee", "#f59e0b"]
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="#11182b",
            plot_bgcolor="#11182b",
            height=380
        )

        st.plotly_chart(fig, use_container_width=True)

    with right:
        st.subheader("📈 Subject Performance")

        subjects = pd.DataFrame({
            "Subject": ["Mathematics", "Reading", "Writing"],
            "Score": [
                filtered["math_score"].mean(),
                filtered["reading_score"].mean(),
                filtered["writing_score"].mean()
            ]
        })

        fig = px.bar(
            subjects,
            x="Subject",
            y="Score",
            color="Subject",
            text_auto=".2f",
            color_discrete_sequence=["#8b5cf6", "#22d3ee", "#f472b6"]
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="#11182b",
            plot_bgcolor="#11182b",
            height=380,
            showlegend=False
        )

        st.plotly_chart(fig, use_container_width=True)

    st.subheader("🔗 Attendance vs Academic Performance")

    fig = px.scatter(
        filtered,
        x="attendance_percent",
        y="average_exam_score",
        color="performance",
        size="study_hours_weekly",
        hover_data=["student_id", "gender"],
        color_discrete_sequence=["#8b5cf6", "#22d3ee"],
        opacity=0.8
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#11182b",
        plot_bgcolor="#11182b",
        height=480
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("💡 Academic Insights")

    col1, col2, col3 = st.columns(3)

    col1.info(
        f"Average attendance is {filtered['attendance_percent'].mean():.1f}%."
    )

    col2.success(
        f"Average academic score is {filtered['average_exam_score'].mean():.2f}."
    )

    col3.warning(
        f"Average study time is {filtered['study_hours_weekly'].mean():.1f} hours/week."
    )

# ---------- SUBJECT ANALYTICS ----------
elif page == "Subject Analytics":

    st.header("📚 Subject Analytics")

    subject = st.selectbox(
        "Choose Subject",
        ["math_score", "reading_score", "writing_score"]
    )

    st.metric("Subject Average", f"{filtered[subject].mean():.2f}")

    fig = px.histogram(
        filtered,
        x=subject,
        nbins=25,
        color_discrete_sequence=["#8b5cf6"]
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#11182b",
        plot_bgcolor="#11182b",
        height=450
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Top 10 Students")

    st.dataframe(
        filtered[["student_id", subject]]
        .sort_values(subject, ascending=False)
        .head(10),
        use_container_width=True
    )

# ---------- ATTENDANCE ----------
elif page == "Attendance Insights":

    st.header("📊 Attendance Insights")

    fig = px.scatter(
        filtered,
        x="attendance_percent",
        y="average_exam_score",
        size="study_hours_weekly",
        color="performance",
        hover_data=["student_id"]
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#11182b",
        plot_bgcolor="#11182b",
        height=450
    )

    st.plotly_chart(fig, use_container_width=True)

    fig = px.histogram(
        filtered,
        x="attendance_percent",
        nbins=25,
        color_discrete_sequence=["#22d3ee"]
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#11182b",
        plot_bgcolor="#11182b",
        height=400
    )

    st.plotly_chart(fig, use_container_width=True)

    corr = filtered[
        ["attendance_percent", "average_exam_score"]
    ].corr().iloc[0, 1]

    st.metric("Attendance-Score Correlation", f"{corr:.3f}")

# ---------- STUDENT EXPLORER ----------
elif page == "Student Explorer":

    st.header("🔍 Student Explorer")

    search = st.text_input("Search Student ID")

    result = filtered

    if search:
        result = filtered[
            filtered["student_id"].str.contains(
                search, case=False, na=False
            )
        ]

    st.dataframe(result, use_container_width=True)

    st.download_button(
        "⬇ Download Filtered Dataset",
        result.to_csv(index=False),
        "student_analytics.csv",
        "text/csv"
    )

st.markdown("---")
st.caption("STUDENT ANALYTICS PRO | SJCIT | DATA VISUALIZATION WITH PYTHON")