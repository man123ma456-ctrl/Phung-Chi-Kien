import json
from datetime import date
from pathlib import Path

import pandas as pd
import streamlit as st

st.set_page_config(page_title="CV online", page_icon="📄", layout="wide")

DATA_FILE = Path(__file__).parent / "All_Data(1).json"


@st.cache_data
def load_data():
    with open(DATA_FILE, encoding="utf-8") as f:
        return json.load(f)


def real_url(url):
    """Chỉ coi là link thật khi có giá trị và không phải link mẫu example."""
    return bool(url) and "example" not in str(url).lower()


def parse_date(value):
    try:
        return date.fromisoformat(value)
    except (TypeError, ValueError):
        return None


def project_status(project):
    if project.get("status"):
        return project["status"]
    start = parse_date(project.get("start_date"))
    end = parse_date(project.get("end_date"))
    today = date.today()
    if start and start > today:
        return "Dự kiến"
    if end and end < today:
        return "Hoàn thành"
    return "Đang thực hiện"


data = load_data()
profile = data["profile"]
skills = pd.DataFrame(data["skills"])
subjects = pd.DataFrame(
    [
        {**s, "school": e["school"]}
        for e in data["education"]
        for s in e["subjects"]
    ]
)

# ---------------- Thanh bên ----------------
st.sidebar.title(profile["full_name"])
st.sidebar.caption(profile["job_title"])
page = st.sidebar.radio(
    "Mục lục",
    [
        "Giới thiệu",
        "Câu chuyện của tôi",
        "Kỹ năng & Học tập",
        "Dự án",
        "Liên hệ",
    ],
)

# ---------------- Giới thiệu ----------------
if page == "Giới thiệu":
    left, right = st.columns([1, 3])
    if real_url(profile.get("avatar_url")):
        left.image(profile["avatar_url"], width=160)
    right.title(f"👋 Xin chào, mình là {profile['full_name']}")
    right.subheader(profile["job_title"])
    right.write(profile["about_me"])
    right.write(f"**Mục tiêu nghề nghiệp:** {profile['career_objective']}")

    c1, c2, c3 = st.columns(3)
    c1.metric("Kỹ năng", len(skills))
    c2.metric("Dự án", len(data["projects"]))
    c3.metric("GPA trung bình", f"{subjects['gpa'].mean():.2f}")

# ---------------- Câu chuyện ----------------
elif page == "Câu chuyện của tôi":
    st.title("📖 Câu chuyện của tôi")
    for item in data["story"]:
        st.subheader(item["question"])
        if item["answer"].strip():
            st.write(item["answer"])
        else:
            st.info("Chưa viết: hãy điền câu trả lời vào mục story trong All_Data.json.")

# ---------------- Kỹ năng & Học tập ----------------
elif page == "Kỹ năng & Học tập":
    st.title("🎯 Kỹ năng & Học tập")

    st.subheader("Kỹ năng")
    categories = sorted(skills["skill_category"].unique())
    chosen = st.multiselect("Lọc theo nhóm kỹ năng", categories, default=categories)
    view = skills[skills["skill_category"].isin(chosen)]
    if view.empty:
        st.info("Hãy chọn ít nhất một nhóm kỹ năng.")
    else:
        st.bar_chart(view.set_index("skill_name")["experience_months"])
        st.dataframe(
            view[["skill_name", "skill_category", "experience_months", "last_used_date"]]
            .rename(
                columns={
                    "skill_name": "Kỹ năng",
                    "skill_category": "Nhóm",
                    "experience_months": "Số tháng kinh nghiệm",
                    "last_used_date": "Lần dùng gần nhất",
                }
            ),
            hide_index=True,
            width="stretch",
        )

    st.subheader("Học tập")
    for edu in data["education"]:
        with st.container(border=True):
            end = edu["end_date"] or "hiện tại"
            st.markdown(f"**{edu['school']}** - {edu['major']} ({edu['degree']})")
            st.caption(f"{edu['start_date']} → {end}")
    left, right = st.columns(2)
    with left:
        st.markdown("**GPA trung bình theo học kỳ**")
        st.line_chart(subjects.groupby("semester")["gpa"].mean())
    with right:
        st.markdown("**GPA từng môn**")
        st.dataframe(
            subjects[["subject_name", "semester", "gpa"]].rename(
                columns={"subject_name": "Môn học", "semester": "Học kỳ", "gpa": "GPA"}
            ),
            hide_index=True,
            width="stretch",
        )

    st.subheader("Chứng chỉ")
    if data["certificates"]:
        st.dataframe(pd.DataFrame(data["certificates"]), hide_index=True, width="stretch")
    else:
        st.info("Chưa có chứng chỉ: thêm vào mục certificates trong All_Data.json.")

# ---------------- Dự án ----------------
elif page == "Dự án":
    st.title("🧩 Dự án")
    projects = data["projects"]
    cats = ["Tất cả"] + sorted({p["project_category"] for p in projects})
    pick = st.selectbox("Lọc theo loại dự án", cats)
    for p in projects:
        if pick != "Tất cả" and p["project_category"] != pick:
            continue
        with st.container(border=True):
            st.subheader(p["project_name"])
            dates = " → ".join(x for x in [p.get("start_date"), p.get("end_date")] if x)
            meta = [p["project_category"], project_status(p)]
            if dates:
                meta.append(dates)
            meta.append("Cá nhân" if p["team_size"] <= 1 else f"Nhóm {p['team_size']} người")
            st.caption(" · ".join(meta))
            st.write(p["description"])
            st.write("**Công nghệ:** " + ", ".join(p["technologies"]))
            if p.get("outcome", "").strip():
                st.write("**Kết quả:** " + p["outcome"])
            b1, b2 = st.columns(2)
            if real_url(p.get("github_url")):
                b1.link_button("GitHub", p["github_url"])
            if real_url(p.get("demo_url")):
                b2.link_button("Demo", p["demo_url"])
            if real_url(p.get("demo_url")) and "streamlit.app" in p["demo_url"]:
                with st.expander("Xem trực tiếp ngay trong CV"):
                    st.iframe(p["demo_url"] + "/?embed=true", height=600)

# ---------------- Liên hệ ----------------
else:
    st.title("📬 Liên hệ")
    st.write(f"Email: {profile['email']}")
    st.write(f"Điện thoại: {profile['phone']}")
    st.write(f"Địa chỉ: {profile['address']}")
    cols = st.columns(3)
    for col, (label, key) in zip(
        cols,
        [("GitHub", "github_url"), ("LinkedIn", "linkedin_url"), ("Portfolio", "portfolio_url")],
    ):
        if real_url(profile.get(key)):
            col.link_button(label, profile[key])