# =============================================================
# DATA ANALYTICS PORTFOLIO - STREAMLIT APP
# Dat file nay va All_Data(1).json trong cung mot thu muc.
# Chay: python -m streamlit run demostreamlit.py
# Yeu cau: streamlit >= 1.37 (dung st.dialog), pandas, plotly
# =============================================================
import json
from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(
    page_title="Data Analytics Portfolio",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

DATA_FILE = Path(__file__).parent / "All_Data(1).json"


@st.cache_data
def load_data():
    with open(DATA_FILE, encoding="utf-8") as f:
        return json.load(f)


data = load_data()
profile = data["profile"]

# -------------------------------------------------------------
# DU LIEU MAU - HAY SUA THEO NANG LUC THAT CUA BAN
# skills: ten ky nang -> (muc hien tai 0-100, muc tieu 0-100, mo ta)
# -------------------------------------------------------------
SKILL_GROUPS = {
    "Data Collection": {
        "icon": "🌐",
        "desc": "Thu thập dữ liệu từ website, API và các nguồn dữ liệu khác nhau.",
        "skills": {
            "Web Scraping": (55, 80, "Thu thập dữ liệu từ trang web bằng requests/BeautifulSoup."),
            "API": (60, 80, "Gọi REST API và xử lý dữ liệu JSON trả về."),
            "Data Acquisition": (65, 85, "Xác định, tải và tổng hợp dữ liệu từ nhiều nguồn."),
        },
    },
    "Data Cleaning": {
        "icon": "🧹",
        "desc": "Làm sạch, biến đổi và kiểm tra chất lượng dữ liệu trước khi phân tích.",
        "skills": {
            "Missing Values": (80, 90, "Phát hiện và xử lý giá trị thiếu (drop, fill, interpolate)."),
            "Data Transformation": (75, 90, "Chuẩn hóa, mã hóa, gom nhóm, pivot dữ liệu."),
            "Data Validation": (70, 85, "Kiểm tra kiểu dữ liệu, khoảng giá trị, trùng lặp."),
        },
    },
    "Data Analysis": {
        "icon": "🔍",
        "desc": "Khám phá dữ liệu, phân tích thống kê và tìm mối tương quan.",
        "skills": {
            "EDA": (80, 90, "Khám phá phân phối, ngoại lai và xu hướng của dữ liệu."),
            "Statistical Analysis": (65, 85, "Kiểm định giả thuyết, thống kê mô tả và suy diễn."),
            "Correlation": (70, 85, "Đo mức độ liên hệ giữa các biến."),
        },
    },
    "Data Visualization": {
        "icon": "📈",
        "desc": "Trực quan hóa dữ liệu bằng các thư viện biểu đồ phổ biến.",
        "skills": {
            "Matplotlib": (70, 85, "Vẽ biểu đồ tĩnh cơ bản và tùy biến chi tiết."),
            "Seaborn": (65, 80, "Biểu đồ thống kê đẹp, nhanh trên nền Matplotlib."),
            "Plotly": (75, 90, "Biểu đồ tương tác với tooltip, zoom và lọc."),
        },
    },
    "Database": {
        "icon": "🗄️",
        "desc": "Truy vấn và quản lý cơ sở dữ liệu quan hệ.",
        "skills": {
            "SQL": (70, 90, "Viết truy vấn SELECT, JOIN, GROUP BY, subquery, window function."),
            "MySQL": (60, 80, "Thiết kế bảng và truy vấn trên MySQL."),
            "PostgreSQL": (50, 75, "Truy vấn và quản lý dữ liệu trên PostgreSQL."),
        },
    },
    "Machine Learning": {
        "icon": "🤖",
        "desc": "Xây dựng mô hình học máy cơ bản cho dự đoán và phân nhóm.",
        "skills": {
            "Regression": (55, 80, "Dự đoán giá trị liên tục (Linear, Ridge, Lasso)."),
            "Classification": (50, 80, "Phân loại (Logistic Regression, Decision Tree, Random Forest)."),
            "Clustering": (45, 75, "Phân cụm dữ liệu (K-Means, Hierarchical)."),
        },
    },
}

# Thong tin chi tiet bo sung cho tung du an (ghep voi JSON theo project_id)
PROJECT_DETAILS = {
    "P01": {
        "languages": ["Python", "SQL"],
        "tools": ["Pandas", "NumPy"],
        "methods": ["Data Cleaning", "EDA", "Statistical Analysis"],
        "data_types": ["Structured Data"],
        "problem": "Phân tích doanh thu theo khu vực và sản phẩm để tìm ra nhóm đóng góp doanh thu lớn nhất và xu hướng theo thời gian.",
        "dataset": {
            "name": "Sales Data (mẫu)",
            "source": "Dữ liệu bán hàng mẫu - thay bằng nguồn thật của bạn",
            "rows": 10000,
            "cols": 12,
            "dtypes": "Số (Quantity, Revenue), Chuỗi (Region, Product), Ngày (Order Date)",
        },
        "preprocessing": [
            "Loại bỏ bản ghi trùng lặp",
            "Điền giá trị thiếu của Quantity bằng trung vị",
            "Chuyển Order Date sang kiểu datetime",
            "Chuẩn hóa tên khu vực và sản phẩm",
        ],
        "eda": [
            "Doanh thu tập trung chủ yếu ở 2 khu vực lớn nhất",
            "Sản phẩm A đóng góp doanh thu cao nhất ở mọi khu vực",
            "Doanh thu tăng rõ vào cuối quý",
        ],
        "results": [
            "Xác định được khu vực và sản phẩm chủ lực",
            "Đề xuất tập trung chiến dịch vào cuối quý",
        ],
        "notebook_url": None,
    },
    "P02": {
        "languages": [],
        "tools": ["Excel", "Power BI"],
        "methods": ["Data Cleaning", "EDA"],
        "data_types": ["Structured Data", "Time Series"],
        "problem": "Xây dựng dashboard theo dõi doanh thu theo thời gian để quản lý nắm nhanh tình hình kinh doanh.",
        "dataset": {
            "name": "Monthly Sales (mẫu)",
            "source": "Tổng hợp từ file Excel - thay bằng nguồn thật của bạn",
            "rows": 1200,
            "cols": 8,
            "dtypes": "Số (Revenue, Orders), Ngày (Month), Chuỗi (Category)",
        },
        "preprocessing": [
            "Làm sạch và thống nhất định dạng ngày trong Excel",
            "Tạo bảng Date và quan hệ giữa các bảng trong Power BI",
            "Tạo measure Revenue, Orders, Growth %",
        ],
        "eda": [
            "Doanh thu có xu hướng tăng theo tháng",
            "Có 1 tháng giảm bất thường cần kiểm tra thêm",
        ],
        "results": [
            "Dashboard giúp theo dõi doanh thu theo tháng và theo nhóm hàng",
            "Giảm thời gian tổng hợp báo cáo thủ công",
        ],
        "notebook_url": None,
    },
}


def sample_df(pid):
    """Dataset mau + bieu do minh hoa (du lieu gia lap)."""
    if pid == "P01":
        return pd.DataFrame({
            "Region": ["Hà Nội", "Hà Nội", "TP.HCM", "TP.HCM", "Đà Nẵng", "Đà Nẵng", "Hải Phòng", "Hải Phòng"],
            "Product": ["A", "B", "A", "B", "A", "B", "A", "B"],
            "Quantity": [320, 210, 410, 260, 150, 120, 95, 80],
            "Revenue": [64000, 42000, 82000, 52000, 30000, 24000, 19000, 16000],
        })
    return pd.DataFrame({
        "Month": [f"2026-{m:02d}" for m in range(1, 9)],
        "Revenue": [52, 55, 61, 58, 66, 71, 69, 78],
        "Orders": [410, 430, 480, 455, 510, 560, 540, 610],
    })


def eda_chart(pid):
    df = sample_df(pid)
    if pid == "P01":
        fig = px.bar(
            df, x="Region", y="Revenue", color="Product", barmode="group",
            hover_data={"Quantity": True, "Revenue": ":,.0f"},
            title="Doanh thu theo khu vực và sản phẩm",
        )
    else:
        fig = px.line(
            df, x="Month", y="Revenue", markers=True,
            hover_data={"Orders": True, "Revenue": ":.0f"},
            labels={"Revenue": "Doanh thu (triệu)"},
            title="Doanh thu theo tháng",
        )
    fig.update_layout(height=380)
    return fig


# -------------------------------------------------------------
# DU LIEU DU AN (JSON + chi tiet bo sung)
# -------------------------------------------------------------
projects = []
for pr in data["projects"]:
    merged = {**pr, **PROJECT_DETAILS.get(pr["project_id"], {})}
    projects.append(merged)

# -------------------------------------------------------------
# GIAO DIEN CHUNG
# -------------------------------------------------------------
with st.sidebar:
    st.title(profile["full_name"])
    st.caption(profile["job_title"])
    st.write(profile["about_me"])
    st.write(f"📍 {profile['address']}")
    st.write(f"✉️ {profile['email']}")
    st.link_button("GitHub", profile["github_url"])
    st.link_button("LinkedIn", profile["linkedin_url"])

st.title("📊 Data Analytics Portfolio")
tab_skills, tab_radar, tab_projects = st.tabs(
    ["1. Tổng quan năng lực", "2. Biểu đồ Radar", "3. Dự án"]
)

# =============================================================
# 1. TONG QUAN NANG LUC - CARD NHOM KY NANG
# =============================================================
with tab_skills:
    st.subheader("Các nhóm kỹ năng xử lý dữ liệu")
    if "selected_group" not in st.session_state:
        st.session_state.selected_group = None

    names = list(SKILL_GROUPS)
    for row_start in range(0, len(names), 3):
        cols = st.columns(3)
        for col, name in zip(cols, names[row_start:row_start + 3]):
            g = SKILL_GROUPS[name]
            with col.container(border=True):
                st.markdown(f"### {g['icon']} {name}")
                st.write(g["desc"])
                st.caption(f"{len(g['skills'])} kỹ năng: " + ", ".join(g["skills"]))
                if st.button("Xem chi tiết", key=f"btn_{name}"):
                    st.session_state.selected_group = name

    sel = st.session_state.selected_group
    if sel:
        g = SKILL_GROUPS[sel]
        with st.container(border=True):
            st.markdown(f"#### {g['icon']} Chi tiết: {sel}")
            for sk, (lvl, tgt, desc) in g["skills"].items():
                c1, c2 = st.columns([1, 3])
                c1.markdown(f"**{sk}**  \n{lvl}/100")
                c2.progress(lvl / 100)
                c2.caption(desc)
    else:
        st.info("Chọn một nhóm kỹ năng để xem chi tiết.")

# =============================================================
# 2. RADAR
# =============================================================
with tab_radar:
    st.subheader("Biểu đồ Radar năng lực chuyên môn")
    c1, c2, c3 = st.columns([2, 1, 1])
    group = c1.selectbox("Nhóm kỹ năng", ["Tất cả"] + list(SKILL_GROUPS))
    show_now = c2.checkbox("Mức hiện tại", value=True)
    show_target = c3.checkbox("Mức mục tiêu", value=True)

    rows = []
    for gname, g in SKILL_GROUPS.items():
        if group in ("Tất cả", gname):
            for sk, (lvl, tgt, desc) in g["skills"].items():
                rows.append({"skill": sk, "group": gname, "level": lvl, "target": tgt, "desc": desc})

    names_ax = [r["skill"] for r in rows]
    custom = [[r["group"], r["desc"]] for r in rows]
    fig = go.Figure()
    for key, label, flag in (("level", "Mức hiện tại", show_now), ("target", "Mức mục tiêu", show_target)):
        if not flag:
            continue
        r_vals = [r[key] for r in rows]
        fig.add_trace(go.Scatterpolar(
            r=r_vals + r_vals[:1],
            theta=names_ax + names_ax[:1],
            customdata=custom + custom[:1],
            fill="toself",
            name=label,
            hovertemplate=(
                "<b>%{theta}</b><br>"
                "Nhóm: %{customdata[0]}<br>"
                "Điểm (%{fullData.name}): <b>%{r}/100</b><br>"
                "%{customdata[1]}<extra></extra>"
            ),
        ))
    fig.update_traces(opacity=0.55, line=dict(width=2))
    fig.update_layout(
        polar=dict(radialaxis=dict(visible=True, range=[0, 100])),
        height=560,
        legend=dict(orientation="h", y=-0.1),
        margin=dict(t=30, b=30),
    )
    if show_now or show_target:
        st.plotly_chart(fig)
    else:
        st.warning("Hãy bật ít nhất một bộ dữ liệu để hiển thị biểu đồ.")

# =============================================================
# 3 + 4 + 5. LOC DU AN, CHI TIET DU AN, TOOLTIP
# =============================================================
@st.dialog("Chi tiết dự án", width="large")
def show_project(p):
    st.header(p["project_name"])
    t = st.tabs([
        "Bài toán", "Dataset", "Preprocessing", "EDA",
        "Visualization", "Results", "Tools",
    ])
    ds = p.get("dataset", {})
    with t[0]:
        st.write(p.get("problem", p["description"]))
        st.caption(f"Thời gian: {p['start_date']} → {p['end_date']} · Nhóm {p['team_size']} người")
    with t[1]:
        st.write(f"**Tên:** {ds.get('name', '-')}")
        st.write(f"**Nguồn:** {ds.get('source', '-')}")
        st.write(f"**Số dòng:** {ds.get('rows', '-'):,} · **Số cột:** {ds.get('cols', '-')}")
        st.write(f"**Kiểu dữ liệu:** {ds.get('dtypes', '-')}")
        st.markdown("**Dataset mẫu:**")
        st.dataframe(sample_df(p["project_id"]), hide_index=True)
    with t[2]:
        for s in p.get("preprocessing", []):
            st.markdown(f"- {s}")
    with t[3]:
        for s in p.get("eda", []):
            st.markdown(f"- {s}")
    with t[4]:
        st.plotly_chart(eda_chart(p["project_id"]), key=f"eda_{p['project_id']}")
    with t[5]:
        for s in p.get("results", []):
            st.markdown(f"- {s}")
    with t[6]:
        st.write("**Công nghệ:** " + p["technologies"].replace(",", ", "))
        st.write("**Phương pháp:** " + ", ".join(p.get("methods", [])))
        c1, c2, c3 = st.columns(3)
        for col, label, url in (
            (c1, "GitHub", p.get("github_url")),
            (c2, "Demo", p.get("demo_url")),
            (c3, "Notebook / Colab", p.get("notebook_url")),
        ):
            if url:
                col.link_button(label, url)
            else:
                col.caption(f"{label}: chưa có")


with tab_projects:
    st.subheader("Dự án xử lý dữ liệu")
    show_all = st.checkbox("Hiển thị tất cả dự án", value=True)
    f1, f2, f3, f4 = st.columns(4)
    sel_lang = f1.multiselect("Ngôn ngữ", ["Python", "R", "SQL"], disabled=show_all)
    sel_tool = f2.multiselect("Công cụ", ["Pandas", "NumPy", "Excel", "Power BI", "Tableau"], disabled=show_all)
    sel_method = f3.multiselect(
        "Phương pháp",
        ["Data Cleaning", "EDA", "Statistical Analysis", "Machine Learning"],
        disabled=show_all,
    )
    sel_type = f4.multiselect(
        "Loại dữ liệu",
        ["Structured Data", "Text Data", "Time Series", "Image Data"],
        disabled=show_all,
    )

    def match(p):
        # Trong cung mot nhom: chi can khop 1 gia tri. Giua cac nhom: phai khop tat ca.
        for key, sel in (
            ("languages", sel_lang), ("tools", sel_tool),
            ("methods", sel_method), ("data_types", sel_type),
        ):
            if sel and not set(sel) & set(p.get(key, [])):
                return False
        return True

    filtered = projects if show_all else [p for p in projects if match(p)]
    st.markdown(f"**Hiển thị {len(filtered)}/{len(projects)} dự án**")

    if not filtered:
        st.info("Không có dự án nào khớp với bộ lọc.")

    for p in filtered:
        ds = p.get("dataset", {})
        with st.container(border=True):
            c1, c2 = st.columns([4, 1])
            with c1:
                st.markdown(f"### {p['project_name']}")
                st.write(p.get("problem", p["description"]))
                st.caption(
                    f"Dataset: {ds.get('name', '-')} · "
                    f"{ds.get('rows', '-')} bản ghi · {ds.get('cols', '-')} thuộc tính"
                )
                st.write("🛠 " + p["technologies"].replace(",", ", "))
                st.write("🧪 " + ", ".join(p.get("methods", [])))
                if p.get("results"):
                    st.write("✅ " + p["results"][0])
            with c2:
                if st.button("Xem chi tiết", key=f"proj_{p['project_id']}"):
                    show_project(p)

    # Bieu do tong quan du an (tooltip: ten du an, cong nghe, chi so chinh)
    if filtered:
        st.markdown("#### Biểu đồ tổng quan dự án")
        pdf = pd.DataFrame([{
            "name": p["project_name"],
            "tech": p["technologies"].replace(",", ", "),
            "rows": p.get("dataset", {}).get("rows", 0),
            "cols": p.get("dataset", {}).get("cols", 0),
            "team": p["team_size"],
            "category": p["project_category"],
        } for p in filtered])
        fig_p = go.Figure()
        for cat, sub in pdf.groupby("category"):
            fig_p.add_trace(go.Scatter(
                x=sub["rows"], y=sub["cols"], mode="markers+text",
                text=sub["name"], textposition="top center", name=cat,
                marker=dict(size=sub["team"] * 18, opacity=0.7),
                customdata=sub[["name", "tech", "team", "rows", "cols"]].values,
                hovertemplate=(
                    "<b>%{customdata[0]}</b><br>"
                    "Công nghệ: %{customdata[1]}<br>"
                    "Thành viên: %{customdata[2]}<br>"
                    "Số bản ghi: %{customdata[3]:,}<br>"
                    "Số thuộc tính: %{customdata[4]}<extra></extra>"
                ),
            ))
        fig_p.update_layout(
            xaxis_title="Số bản ghi", yaxis_title="Số thuộc tính",
            height=420, margin=dict(t=30),
        )
        st.plotly_chart(fig_p)
