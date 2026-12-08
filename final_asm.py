
import json
from pathlib import Path
from datetime import datetime

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go


# ==========================================
# 1. CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Phung Chi Kien | Data Analyst",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# 2. LOAD JSON DATA
# ==========================================

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "All_Data(1).json"

@st.cache_data
def load_data():
    with open(DATA_PATH, "r", encoding="utf-8") as file:
        return json.load(file)

data = load_data()


try:
    data = load_data()
except FileNotFoundError:
    st.error("Không tìm thấy file All_data(1).json.")
    st.info("Hãy đặt file JSON cùng thư mục với final_asm.py.")
    st.stop()
except json.JSONDecodeError as error:
    st.error(f"File JSON không hợp lệ: {error}")
    st.stop()


# ==========================================
# 3. EXTRACT DATA
# ==========================================

profile = data.get("profile", {})
story = data.get("story", [])
skills = pd.DataFrame(data.get("skills", []))
projects = pd.DataFrame(data.get("projects", []))
education = data.get("education", [])
certificates = data.get("certificates", [])



# ==========================================
# 4. CUSTOM CSS - LIGHT THEME
# ==========================================

st.markdown("""
<style>
    /* Main background */
    .stApp {
        background-color: #F4F7FB;
        color: #243247;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: #E8EFF8;
        border-right: 1px solid #D5DFEC;
    }

    [data-testid="stSidebar"] * {
        color: #243247 !important;
    }

    /* Main text */
    h1, h2, h3, h4, p, label {
        color: #243247;
    }

    /* Hero banner */
    .hero {
        padding: 35px;
        border-radius: 18px;
        background: linear-gradient(120deg, #DCEBFF, #C5DDFB);
        margin-bottom: 25px;
        border: 1px solid #B5D0F0;
    }

    .hero h1 {
        color: #173B70;
        font-size: 42px;
        margin-bottom: 5px;
    }

    .hero h3 {
        color: #1769AA;
        font-weight: 600;
    }

    .hero p {
        color: #344B67;
        font-size: 16px;
    }

    /* Section title */
    .section-title {
        color: #1769AA;
        font-size: 27px;
        font-weight: bold;
        margin-top: 15px;
        margin-bottom: 15px;
    }

    /* Information cards */
    .info-card {
        background-color: #FFFFFF;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #D5DFEC;
        margin-bottom: 15px;
    }

    .info-card h3 {
        color: #1769AA;
    }

    .info-card p {
        color: #344B67;
    }

    .small-text {
        color: #64748B;
        font-size: 13px;
    }

    /* Metric cards */
    [data-testid="stMetric"] {
        background-color: #FFFFFF;
        border: 1px solid #D5DFEC;
        padding: 16px;
        border-radius: 12px;
    }

    [data-testid="stMetricLabel"] {
        color: #52657D !important;
    }

    [data-testid="stMetricValue"] {
        color: #1769AA !important;
    }

    /* Dataframes */
    [data-testid="stDataFrame"] {
        background-color: #FFFFFF;
        border-radius: 10px;
    }

    /* Buttons */
    .stButton button {
        background-color: #1769AA;
        color: white;
        border-radius: 8px;
        border: none;
    }

    .stButton button:hover {
        background-color: #12548A;
        color: white;
    }

    /* Links */
    a {
        color: #1769AA !important;
        font-weight: 600;
    }

    /* Divider */
    hr {
        border-color: #D5DFEC;
    }

    /* Alert boxes */
    [data-testid="stAlert"] {
        border-radius: 10px;
    }
</style>
""", unsafe_allow_html=True)



# ==========================================
# 5. SIDEBAR NAVIGATION
# ==========================================

st.sidebar.title("📊 MY PORTFOLIO")
st.sidebar.caption("Data Analyst Portfolio")

menu = st.sidebar.radio(
    "NAVIGATION",
    [
        "🏠 Overview",
        "📖 My Story",
        "🛠️ Skills",
        "💼 Projects",
        "🎓 Education",
        "📜 Certificates",
        "📈 Analytics",
        "🗺️ Geographical Map"
    ]
)

st.sidebar.divider()

st.sidebar.markdown("### Contact")

if profile.get("email"):
    st.sidebar.write(f"📧 {profile['email']}")

if profile.get("phone"):
    st.sidebar.write(f"📱 {profile['phone']}")

if profile.get("address"):
    st.sidebar.write(f"📍 {profile['address']}")

if profile.get("github_url"):
    st.sidebar.markdown(f"[GitHub]({profile['github_url']})")

if profile.get("linkedin_url"):
    st.sidebar.markdown(f"[LinkedIn]({profile['linkedin_url']})")


# ==========================================
# 6. OVERVIEW PAGE
# ==========================================

if menu == "🏠 Overview":

    st.markdown(f"""
    <div class="hero">
        <h1>{profile.get('full_name', 'My Portfolio')}</h1>
        <h3>{profile.get('job_title', 'Data Analyst')}</h3>
        <p>{profile.get('about_me', '')}</p>
        <p>🎯 {profile.get('career_objective', '')}</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">Portfolio Overview</div>',
                unsafe_allow_html=True)

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Total Skills", len(skills))

    with col2:
        st.metric("Total Projects", len(projects))

    with col3:
        st.metric("Certificates", len(certificates))

    with col4:
        st.metric("Education", len(education))

    st.divider()

    st.subheader("👨‍💻 About Me")

    col1, col2 = st.columns([2, 1])

    with col1:
        st.write(profile.get("about_me", ""))
        st.write("**Career Objective:**")
        st.write(profile.get("career_objective", ""))

    with col2:
        st.markdown(
            f"""
            <div class="info-card">
                <h3>Personal Information</h3>
                <p>📍 {profile.get('address', 'Not provided')}</p>
                <p>📧 {profile.get('email', 'Not provided')}</p>
                <p>📱 {profile.get('phone', 'Not provided')}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.divider()

    st.subheader("⭐ Featured Skills")

    if not skills.empty and "skill_name" in skills.columns:
        skill_cols = st.columns(min(4, len(skills)))

        for i, (_, skill) in enumerate(skills.iterrows()):
            with skill_cols[i % len(skill_cols)]:
                st.info(f"**{skill['skill_name']}**")

    st.subheader("🚀 Featured Projects")

    if not projects.empty:
        for _, project in projects.head(3).iterrows():
            with st.container(border=True):
                st.markdown(f"### {project.get('project_name', 'Project')}")
                st.write(project.get("description", ""))
                st.caption(
                    f"Category: {project.get('project_category', 'N/A')}"
                )


# ==========================================
# 7. MY STORY PAGE
# ==========================================

elif menu == "📖 My Story":

    st.title("📖 My Story")
    st.caption("My journey in Data Analytics")

    for i, item in enumerate(story, start=1):

        with st.container(border=True):
            st.subheader(f"{i}. {item.get('question', '')}")
            st.write(item.get("answer", ""))


# ==========================================
# 8. SKILLS PAGE
# ==========================================

elif menu == "🛠️ Skills":

    st.title("🛠️ Technical Skills")

    if skills.empty:
        st.warning("Chưa có dữ liệu kỹ năng.")
    else:
        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Skills Overview")

            if "skill_category" in skills.columns:
                category_data = (
                    skills.groupby("skill_category")
                    .size()
                    .reset_index(name="Number of Skills")
                )

                fig = px.pie(
                    category_data,
                    names="skill_category",
                    values="Number of Skills",
                    hole=0.45,
                    title="Skills by Category"
                )

                st.plotly_chart(fig, use_container_width=True)

        with col2:
            st.subheader("Learning Experience")

            if "experience_months" in skills.columns:
                fig = px.bar(
                    skills,
                    x="skill_name",
                    y="experience_months",
                    color="skill_category",
                    title="Experience by Skill",
                    labels={
                        "skill_name": "Skill",
                        "experience_months": "Months"
                    }
                )

                st.plotly_chart(fig, use_container_width=True)

        st.divider()

        st.subheader("Detailed Skills")

        display_columns = [
            col for col in [
                "skill_name",
                "skill_category",
                "experience_months",
                "last_used_date"
            ]
            if col in skills.columns
        ]

        st.dataframe(
            skills[display_columns],
            use_container_width=True,
            hide_index=True
        )


# ==========================================
# 9. PROJECTS PAGE
# ==========================================

elif menu == "💼 Projects":

    st.title("💼 My Projects")
    st.caption("Data Analytics and Visualization Projects")

    if projects.empty:
        st.warning("Chưa có dữ liệu dự án.")
    else:
        categories = ["All"]

        if "project_category" in projects.columns:
            categories += sorted(
                projects["project_category"].dropna().unique().tolist()
            )

        selected_category = st.selectbox(
            "Filter by project category",
            categories
        )

        filtered_projects = projects.copy()

        if selected_category != "All":
            filtered_projects = filtered_projects[
                filtered_projects["project_category"] == selected_category
            ]

        for _, project in filtered_projects.iterrows():

            with st.container(border=True):

                st.subheader(
                    f"🚀 {project.get('project_name', 'Project')}"
                )

                st.write(project.get("description", ""))

                col1, col2 = st.columns(2)

                with col1:
                    st.write(
                        f"**Category:** {project.get('project_category', 'N/A')}"
                    )

                    st.write(
                        f"**Technologies:** {project.get('technologies', 'N/A')}"
                    )

                with col2:
                    st.write(
                        f"**Start date:** {project.get('start_date', 'N/A')}"
                    )

                    st.write(
                        f"**End date:** {project.get('end_date', 'N/A')}"
                    )

                    st.write(
                        f"**Team size:** {project.get('team_size', 'N/A')}"
                    )

                github = project.get("github_url")
                demo = project.get("demo_url")

                if github:
                    st.markdown(f"[GitHub Repository]({github})")

                if demo:
                    st.markdown(f"[Live Demo]({demo})")


# ==========================================
# 10. EDUCATION PAGE
# ==========================================

elif menu == "🎓 Education":

    st.title("🎓 Education")

    if not education:
        st.warning("Chưa có dữ liệu học vấn.")
    else:
        for edu in education:

            with st.container(border=True):

                st.subheader(edu.get("school", "School"))

                st.write(f"**Major:** {edu.get('major', 'N/A')}")
                st.write(f"**Degree:** {edu.get('degree', 'N/A')}")

                st.write(
                    f"**Start date:** {edu.get('start_date', 'N/A')}"
                )

                end_date = edu.get("end_date", "unknown")

                if end_date and end_date.lower() != "unknown":
                    st.write(f"**End date:** {end_date}")
                else:
                    st.write("**End date:** Currently studying")

                subjects = edu.get("subjects", [])

                if subjects:
                    st.markdown("### Academic Performance")

                    subject_df = pd.DataFrame(subjects)

                    st.dataframe(
                        subject_df,
                        use_container_width=True,
                        hide_index=True
                    )

                    if "subject_name" in subject_df.columns and "gpa" in subject_df.columns:
                        fig = px.bar(
                            subject_df,
                            x="subject_name",
                            y="gpa",
                            color="gpa",
                            title="GPA by Subject",
                            range_y=[0, 10]
                        )

                        st.plotly_chart(
                            fig,
                            use_container_width=True
                        )


# ==========================================
# 11. CERTIFICATES PAGE
# ==========================================

elif menu == "📜 Certificates":

    st.title("📜 Certificates")

    if not certificates:
        st.warning("Chưa có dữ liệu chứng chỉ.")
    else:
        cert_df = pd.DataFrame(certificates)

        if "cert_category" in cert_df.columns:
            cert_categories = ["All"] + sorted(
                cert_df["cert_category"].dropna().unique().tolist()
            )

            selected_cert = st.selectbox(
                "Filter certificates",
                cert_categories
            )

            if selected_cert != "All":
                cert_df = cert_df[
                    cert_df["cert_category"] == selected_cert
                ]

        for _, cert in cert_df.iterrows():

            with st.container(border=True):

                st.subheader(
                    f"🏅 {cert.get('cert_name', 'Certificate')}"
                )

                st.write(
                    f"**Organization:** {cert.get('issuing_organization', 'N/A')}"
                )

                st.write(
                    f"**Category:** {cert.get('cert_category', 'N/A')}"
                )

                st.write(
                    f"**Issue date:** {cert.get('issue_date', 'N/A')}"
                )

                credential_url = cert.get("credential_url")

                if credential_url:
                    st.markdown(
                        f"[🔗 Verify Certificate]({credential_url})"
                    )


# ==========================================
# 12. ANALYTICS PAGE
# ==========================================

elif menu == "📈 Analytics":

    st.title("📈 Portfolio Analytics")

    st.caption(
        "An overview of skills, projects, education and learning progress."
    )

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Number of Skills", len(skills))
        st.metric("Number of Projects", len(projects))

    with col2:
        st.metric("Number of Certificates", len(certificates))
        st.metric("Education Records", len(education))

    st.divider()

    st.subheader("1. Skills Distribution")

    if not skills.empty and "skill_category" in skills.columns:

        fig = px.histogram(
            skills,
            x="skill_category",
            color="skill_category",
            title="Number of Skills by Category"
        )

        st.plotly_chart(fig, use_container_width=True)

    st.subheader("2. Experience Analysis")

    if not skills.empty and "experience_months" in skills.columns:

        fig = px.bar(
            skills.sort_values("experience_months", ascending=True),
            x="experience_months",
            y="skill_name",
            orientation="h",
            color="experience_months",
            title="Experience Months by Skill",
            labels={
                "experience_months": "Months",
                "skill_name": "Skill"
            }
        )

        st.plotly_chart(fig, use_container_width=True)

    st.subheader("3. Project Categories")

    if not projects.empty and "project_category" in projects.columns:

        project_count = (
            projects.groupby("project_category")
            .size()
            .reset_index(name="Number of Projects")
        )

        fig = px.pie(
            project_count,
            names="project_category",
            values="Number of Projects",
            title="Project Distribution",
            hole=0.4
        )

        st.plotly_chart(fig, use_container_width=True)

    st.subheader("4. Certificates by Category")

    if certificates:

        cert_df = pd.DataFrame(certificates)

        if "cert_category" in cert_df.columns:

            cert_count = (
                cert_df.groupby("cert_category")
                .size()
                .reset_index(name="Number of Certificates")
            )

            fig = px.bar(
                cert_count,
                x="cert_category",
                y="Number of Certificates",
                color="cert_category",
                title="Certificate Distribution"
            )

            st.plotly_chart(fig, use_container_width=True)


# ==========================================
# GEOGRAPHICAL VISUALIZATION
# ==========================================

elif menu == "🗺️ Geographical Map":

    st.title("🗺️ Geographical Visualization")
    st.caption("Interactive map of wards in Bac Ninh Province")

    # Find GeoJSON file
    geojson_path = BASE_DIR / "data" / "tinh.geojson"

    if not geojson_path.exists():
        # Fallback if the file is in the root directory
        geojson_path = BASE_DIR / "tinh.geojson"

    if not geojson_path.exists():
        st.error("Cannot find tinh.geojson.")
        st.info(
            "Please upload tinh.geojson into the data folder "
            "or the same folder as final_asm.py."
        )
        st.stop()

    try:
        with open(geojson_path, "r", encoding="utf-8") as file:
            geojson_data = json.load(file)

        features = geojson_data.get("features", [])

        if not features:
            st.warning("GeoJSON does not contain any features.")
            st.stop()

        # Get ward names from GeoJSON properties
        ward_names = []

        for feature in features:
            properties = feature.get("properties", {})
            ward_name = properties.get("ten_file", "Unknown")

            ward_names.append(ward_name)

        unique_wards = sorted(set(ward_names))

        st.metric("Total GeoJSON features", len(features))
        st.metric("Unique source files", len(unique_wards))

        # Ward selector
        selected_ward = st.selectbox(
            "Select an area",
            ["All areas"] + unique_wards
        )

        # Filter GeoJSON features
        if selected_ward != "All areas":
            filtered_features = [
                feature for feature in features
                if feature.get("properties", {}).get("ten_file")
                == selected_ward
            ]
        else:
            filtered_features = features

        filtered_geojson = {
            "type": "FeatureCollection",
            "features": filtered_features
        }

        locations = [
            feature.get("properties", {}).get("ten_file", "Unknown")
            for feature in filtered_features
        ]

        # Draw interactive map
        fig = go.Figure(
            go.Choroplethmapbox(
                geojson=filtered_geojson,
                locations=locations,
                z=[1] * len(locations),
                featureidkey="properties.ten_file",
                colorscale=[
                    [0, "#60A5FA"],
                    [1, "#2563EB"]
                ],
                marker_opacity=0.65,
                marker_line_width=1,
                marker_line_color="white",
                showscale=False,
                hovertemplate=(
                    "<b>%{location}</b><extra></extra>"
                )
            )
        )

        fig.update_layout(
            mapbox_style="open-street-map",
            mapbox_zoom=7,
            mapbox_center={
                "lat": 21.15,
                "lon": 106.1
            },
            margin={"r": 0, "t": 10, "l": 0, "b": 0},
            height=650
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.success(
            f"Displaying {len(filtered_features)} geographic features."
        )

    except Exception as error:
        st.error(f"Error loading map: {error}")

# ==========================================
# 13. FOOTER
# ==========================================

st.divider()

st.markdown(
    """
    <div style="text-align:center; color:#8b949e; padding:15px;">
        Built with Python & Streamlit
        <br>
        Data Analyst Portfolio
    </div>
    """,
    unsafe_allow_html=True
)

