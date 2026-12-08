
import json
from pathlib import Path

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go


# =====================================================
# 1. PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Phung Chi Kien | Data Analyst",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# 2. FILE PATHS
# =====================================================

BASE_DIR = Path(__file__).resolve().parent

DATA_PATH = BASE_DIR / "All_Data(1).json"

GEOJSON_PATH = BASE_DIR / "data" / "tinh.geojson"

# Fallback if GeoJSON is stored in the root folder
if not GEOJSON_PATH.exists():
    GEOJSON_PATH = BASE_DIR / "tinh.geojson"


# =====================================================
# 3. LOAD DATA
# =====================================================

@st.cache_data
def load_data():
    with open(DATA_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


@st.cache_data
def load_geojson(path):
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


try:
    data = load_data()

except FileNotFoundError:
    st.error("Không tìm thấy All_Data(1).json.")
    st.info("Kiểm tra tên file và vị trí trong GitHub.")
    st.stop()

except json.JSONDecodeError as error:
    st.error(f"File JSON không hợp lệ: {error}")
    st.stop()


# Extract data
profile = data.get("profile", {})
story = data.get("story", [])
skills = pd.DataFrame(data.get("skills", []))
projects = pd.DataFrame(data.get("projects", []))
education = data.get("education", [])
certificates = data.get("certificates", [])


# =====================================================
# 4. LIGHT THEME CSS
# =====================================================

st.markdown("""
<style>
    .stApp {
        background-color: #F4F7FB;
        color: #243247;
    }

    [data-testid="stSidebar"] {
        background-color: #E8EFF8;
        border-right: 1px solid #D5DFEC;
    }

    [data-testid="stSidebar"] * {
        color: #243247;
    }

    h1, h2, h3, h4 {
        color: #173B70;
    }

    p, label {
        color: #344B67;
    }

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
    }

    .hero h3 {
        color: #1769AA;
    }

    .hero p {
        color: #344B67;
        font-size: 16px;
    }

    .section-title {
        color: #1769AA;
        font-size: 27px;
        font-weight: bold;
    }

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

    hr {
        border-color: #D5DFEC;
    }
</style>
""", unsafe_allow_html=True)


# =====================================================
# 5. SIDEBAR
# =====================================================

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

st.sidebar.subheader("Contact")

if profile.get("email"):
    st.sidebar.write(f"📧 {profile['email']}")

if profile.get("phone"):
    st.sidebar.write(f"📱 {profile['phone']}")

if profile.get("address"):
    st.sidebar.write(f"📍 {profile['address']}")

github_url = profile.get("github_url")

if github_url and "example.com" not in github_url:
    st.sidebar.markdown(f"[GitHub]({github_url})")

linkedin_url = profile.get("linkedin_url")

if linkedin_url and "example.com" not in linkedin_url:
    st.sidebar.markdown(f"[LinkedIn]({linkedin_url})")


# =====================================================
# 6. OVERVIEW
# =====================================================

if menu == "🏠 Overview":

    st.markdown(
        f"""
        <div class="hero">
            <h1>{profile.get('full_name', 'My Portfolio')}</h1>
            <h3>{profile.get('job_title', 'Data Analyst')}</h3>
            <p>{profile.get('about_me', '')}</p>
            <p>🎯 {profile.get('career_objective', '')}</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.title("Portfolio Overview")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Skills", len(skills))
    c2.metric("Total Projects", len(projects))
    c3.metric("Certificates", len(certificates))
    c4.metric("Education", len(education))

    st.divider()

    st.subheader("👨‍💻 About Me")

    col1, col2 = st.columns([2, 1])

    with col1:
        st.write(profile.get("about_me", ""))

        st.markdown("### Career Objective")
        st.write(profile.get("career_objective", ""))

    with col2:
        st.markdown(
            f"""
            <div class="info-card">
                <h3>Personal Information</h3>
                <p>📍 {profile.get('address', 'N/A')}</p>
                <p>📧 {profile.get('email', 'N/A')}</p>
                <p>📱 {profile.get('phone', 'N/A')}</p>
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
                st.info(skill["skill_name"])

    st.subheader("🚀 Featured Projects")

    if not projects.empty:
        for _, project in projects.head(3).iterrows():
            with st.container(border=True):
                st.markdown(
                    f"### {project.get('project_name', 'Project')}"
                )
                st.write(project.get("description", ""))


# =====================================================
# 7. MY STORY
# =====================================================

elif menu == "📖 My Story":

    st.title("📖 My Story")
    st.caption("My journey in Data Analytics")

    for i, item in enumerate(story, start=1):

        with st.container(border=True):
            st.subheader(
                f"{i}. {item.get('question', '')}"
            )
            st.write(item.get("answer", ""))


# =====================================================
# 8. SKILLS
# =====================================================

elif menu == "🛠️ Skills":

    st.title("🛠️ Technical Skills")

    if skills.empty:
        st.warning("No skill data available.")

    else:
        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Skills by Category")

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
                    title="Skills Distribution"
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

        with col2:
            st.subheader("Experience by Skill")

            if "experience_months" in skills.columns:

                fig = px.bar(
                    skills,
                    x="skill_name",
                    y="experience_months",
                    color="skill_category",
                    title="Experience Months",
                    labels={
                        "skill_name": "Skill",
                        "experience_months": "Months"
                    }
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

        st.subheader("Detailed Skills")

        columns = [
            col for col in [
                "skill_name",
                "skill_category",
                "experience_months",
                "last_used_date"
            ]
            if col in skills.columns
        ]

        st.dataframe(
            skills[columns],
            use_container_width=True,
            hide_index=True
        )


# =====================================================
# 9. PROJECTS
# =====================================================

elif menu == "💼 Projects":

    st.title("💼 My Projects")

    if projects.empty:
        st.warning("No project data available.")

    else:
        categories = ["All"]

        if "project_category" in projects.columns:
            categories += sorted(
                projects["project_category"].dropna().unique().tolist()
            )

        selected_category = st.selectbox(
            "Filter by category",
            categories
        )

        filtered_projects = projects.copy()

        if selected_category != "All":
            filtered_projects = filtered_projects[
                filtered_projects["project_category"]
                == selected_category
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
                        f"**Category:** "
                        f"{project.get('project_category', 'N/A')}"
                    )
                    st.write(
                        f"**Technologies:** "
                        f"{project.get('technologies', 'N/A')}"
                    )

                with col2:
                    st.write(
                        f"**Start:** {project.get('start_date', 'N/A')}"
                    )
                    st.write(
                        f"**End:** {project.get('end_date', 'N/A')}"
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


# =====================================================
# 10. EDUCATION
# =====================================================

elif menu == "🎓 Education":

    st.title("🎓 Education")

    if not education:
        st.warning("No education data available.")

    for edu in education:

        with st.container(border=True):

            st.subheader(edu.get("school", "School"))

            st.write(f"**Major:** {edu.get('major', 'N/A')}")
            st.write(f"**Degree:** {edu.get('degree', 'N/A')}")
            st.write(f"**Start date:** {edu.get('start_date', 'N/A')}")

            end_date = edu.get("end_date", "unknown")

            if end_date and str(end_date).lower() != "unknown":
                st.write(f"**End date:** {end_date}")
            else:
                st.write("**End date:** Currently studying")

            subjects = edu.get("subjects", [])

            if subjects:
                subject_df = pd.DataFrame(subjects)

                st.subheader("Academic Performance")

                st.dataframe(
                    subject_df,
                    use_container_width=True,
                    hide_index=True
                )

                if {"subject_name", "gpa"}.issubset(subject_df.columns):

                    fig = px.bar(
                        subject_df,
                        x="subject_name",
                        y="gpa",
                        color="gpa",
                        range_y=[0, 10],
                        title="GPA by Subject"
                    )

                    st.plotly_chart(
                        fig,
                        use_container_width=True
                    )


# =====================================================
# 11. CERTIFICATES
# =====================================================

elif menu == "📜 Certificates":

    st.title("📜 Certificates")

    if not certificates:
        st.warning("No certificate data available.")

    else:
        cert_df = pd.DataFrame(certificates)

        if "cert_category" in cert_df.columns:

            categories = ["All"] + sorted(
                cert_df["cert_category"].dropna().unique().tolist()
            )

            selected_category = st.selectbox(
                "Filter by category",
                categories
            )

            if selected_category != "All":
                cert_df = cert_df[
                    cert_df["cert_category"] == selected_category
                ]

        for _, cert in cert_df.iterrows():

            with st.container(border=True):

                st.subheader(
                    f"🏅 {cert.get('cert_name', 'Certificate')}"
                )

                st.write(
                    f"**Organization:** "
                    f"{cert.get('issuing_organization', 'N/A')}"
                )

                st.write(
                    f"**Category:** {cert.get('cert_category', 'N/A')}"
                )

                st.write(
                    f"**Issue date:** {cert.get('issue_date', 'N/A')}"
                )

                url = cert.get("credential_url")

                if url:
                    st.markdown(
                        f"[🔗 Verify Certificate]({url})"
                    )


# =====================================================
# 12. INTERACTIVE ANALYTICS DASHBOARD
# =====================================================

elif menu == "📈 Analytics":

    st.title("📈 Interactive Analytics Dashboard")

    st.caption(
        "Explore skills, projects and certificates using interactive filters."
    )

    # -----------------------------
    # FILTERS
    # -----------------------------

    col1, col2 = st.columns(2)

    with col1:

        if not skills.empty and "skill_category" in skills.columns:

            skill_categories = ["All"] + sorted(
                skills["skill_category"].dropna().unique().tolist()
            )

            selected_skill_category = st.selectbox(
                "Select skill category",
                skill_categories
            )

        else:
            selected_skill_category = "All"

    with col2:

        if not projects.empty and "project_category" in projects.columns:

            project_categories = ["All"] + sorted(
                projects["project_category"].dropna().unique().tolist()
            )

            selected_project_category = st.selectbox(
                "Select project category",
                project_categories
            )

        else:
            selected_project_category = "All"

    # Apply filters

    filtered_skills = skills.copy()
    filtered_projects = projects.copy()

    if (
        selected_skill_category != "All"
        and "skill_category" in filtered_skills.columns
    ):
        filtered_skills = filtered_skills[
            filtered_skills["skill_category"]
            == selected_skill_category
        ]

    if (
        selected_project_category != "All"
        and "project_category" in filtered_projects.columns
    ):
        filtered_projects = filtered_projects[
            filtered_projects["project_category"]
            == selected_project_category
        ]

    st.divider()

    # -----------------------------
    # KPI CARDS
    # -----------------------------

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Skills", len(filtered_skills))
    c2.metric("Projects", len(filtered_projects))
    c3.metric("Certificates", len(certificates))
    c4.metric("Education", len(education))

    st.divider()

    # -----------------------------
    # SKILLS CHART
    # -----------------------------

    st.subheader("1. Experience by Skill")

    if (
        not filtered_skills.empty
        and "experience_months" in filtered_skills.columns
    ):

        fig = px.bar(
            filtered_skills,
            x="skill_name",
            y="experience_months",
            color="skill_category",
            title="Experience Months by Skill",
            labels={
                "skill_name": "Skill",
                "experience_months": "Months"
            },
            text="experience_months"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    else:
        st.info("No skill data for this filter.")

    # -----------------------------
    # SKILL CATEGORY CHART
    # -----------------------------

    st.subheader("2. Skills Distribution")

    if (
        not filtered_skills.empty
        and "skill_category" in filtered_skills.columns
    ):

        category_data = (
            filtered_skills.groupby("skill_category")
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

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # -----------------------------
    # PROJECT CHART
    # -----------------------------

    st.subheader("3. Project Distribution")

    if (
        not filtered_projects.empty
        and "project_category" in filtered_projects.columns
    ):

        project_data = (
            filtered_projects.groupby("project_category")
            .size()
            .reset_index(name="Number of Projects")
        )

        fig = px.bar(
            project_data,
            x="project_category",
            y="Number of Projects",
            color="project_category",
            title="Projects by Category"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    else:
        st.info("No project data for this filter.")

    # -----------------------------
    # CERTIFICATE CHART
    # -----------------------------

    st.subheader("4. Certificate Distribution")

    if certificates:

        cert_df = pd.DataFrame(certificates)

        if "cert_category" in cert_df.columns:

            cert_data = (
                cert_df.groupby("cert_category")
                .size()
                .reset_index(name="Number of Certificates")
            )

            fig = px.pie(
                cert_data,
                names="cert_category",
                values="Number of Certificates",
                hole=0.4,
                title="Certificates by Category"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )


# =====================================================
# 13. GEOGRAPHICAL VISUALIZATION
# =====================================================

elif menu == "🗺️ Geographical Map":

    st.title("🗺️ Geographical Visualization")

    st.caption(
        "Interactive map of wards in Bac Ninh Province"
    )

    if not GEOJSON_PATH.exists():

        st.error("Không tìm thấy file tinh.geojson.")

        st.info(
            "Hãy kiểm tra file data/tinh.geojson "
            "đã được upload lên GitHub chưa."
        )

    else:

        try:

            geojson_data = load_geojson(str(GEOJSON_PATH))

            features = geojson_data.get("features", [])

            if not features:

                st.warning("GeoJSON không có dữ liệu địa lý.")

            else:

                # Extract ward identifiers
                ward_names = []

                for feature in features:

                    properties = feature.get("properties", {})

                    ward_name = properties.get(
                        "ten_file",
                        "Unknown"
                    )

                    ward_names.append(ward_name)

                unique_wards = sorted(set(ward_names))

                # Summary
                col1, col2 = st.columns(2)

                col1.metric(
                    "Total GeoJSON features",
                    len(features)
                )

                col2.metric(
                    "Unique source files",
                    len(unique_wards)
                )

                st.divider()

                # Ward filter
                selected_ward = st.selectbox(
                    "Select a ward",
                    ["All areas"] + unique_wards
                )

                if selected_ward == "All areas":

                    filtered_features = features

                else:

                    filtered_features = [
                        feature
                        for feature in features
                        if feature.get("properties", {}).get(
                            "ten_file"
                        ) == selected_ward
                    ]

                filtered_geojson = {
                    "type": "FeatureCollection",
                    "features": filtered_features
                }

                locations = [
                    feature.get("properties", {}).get(
                        "ten_file",
                        "Unknown"
                    )
                    for feature in filtered_features
                ]

                # Map
                fig = go.Figure(
                    go.Choroplethmap(
                        geojson=filtered_geojson,
                        locations=locations,
                        z=[1] * len(locations),
                        featureidkey="properties.ten_file",
                        colorscale=[
                            [0, "#93C5FD"],
                            [1, "#2563EB"]
                        ],
                        marker_opacity=0.7,
                        marker_line_width=1,
                        marker_line_color="white",
                        showscale=False,
                        hovertemplate=(
                            "<b>%{location}</b><extra></extra>"
                        )
                    )
                )

                fig.update_layout(
                    map={
                        "style": "open-street-map",
                        "zoom": 7,
                        "center": {
                            "lat": 21.15,
                            "lon": 106.1
                        }
                    },
                    margin={
                        "r": 0,
                        "t": 10,
                        "l": 0,
                        "b": 0
                    },
                    height=650
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

                st.success(
                    f"Displaying {len(filtered_features)} geographic features."
                )

                st.caption(
                    "Source: GeoJSON generated from gop_geojson.py"
                )

        except Exception as error:

            st.error(
                f"Error loading map: {error}"
            )


# =====================================================
# 14. FOOTER
# =====================================================

st.divider()

st.markdown(
    """
    <div style="
        text-align:center;
        color:#64748B;
        padding:20px;
    ">
        <b>Phung Chi Kien | Data Analyst Portfolio</b>
        <br>
        Built with Python, Streamlit and Plotly
    </div>
    """,
    unsafe_allow_html=True
)
