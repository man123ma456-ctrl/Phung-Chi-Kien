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
    page_title="Data Analytics Portfolio - Lab 6",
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

st.title("📊 Data Analytics Portfolio - Dashboard Lab 6")
# =============================================================
# LAB 6 - DASHBOARD CA NHAN
# Ky nang va du an dung lai du lieu o tren (SKILL_GROUPS, JSON).
# Cac bang duoi day la DU LIEU MAU -> HAY SUA THEO DU LIEU THAT.
# =============================================================
COURSES = pd.DataFrame([
    ("HK1", "Python cơ bản", 3, 8.5), ("HK1", "Toán rời rạc", 3, 6.0), ("HK1", "Tin học đại cương", 2, 9.0),
    ("HK2", "Cơ sở dữ liệu", 3, 7.5), ("HK2", "Thống kê", 3, 4.5), ("HK2", "Python nâng cao", 3, 8.0),
    ("HK3", "Trực quan hóa dữ liệu", 3, 9.0), ("HK3", "Khai phá dữ liệu", 3, 8.5), ("HK3", "Học máy", 3, 7.0),
], columns=["Học kỳ", "Môn học", "Tín chỉ", "Điểm"])  # điểm hệ 10, >= 5 là đạt

MONTHS = ["T9", "T10", "T11", "T12"]  # các mốc thời gian theo dõi kỹ năng
# Mức kỹ năng ở mốc đầu (T9). Mức hiện tại lấy từ SKILL_GROUPS, các mốc giữa được nội suy.
SKILL_START = {
    "Web Scraping": 30, "API": 35, "Data Acquisition": 40, "Missing Values": 55, "Data Transformation": 50,
    "Data Validation": 45, "EDA": 50, "Statistical Analysis": 35, "Correlation": 45, "Matplotlib": 50,
    "Seaborn": 40, "Plotly": 40, "SQL": 45, "MySQL": 35, "PostgreSQL": 25,
    "Regression": 20, "Classification": 15, "Clustering": 10,
}

CERTS = pd.DataFrame([
    ("Google Data Analytics", "Data Analysis", 2025, "Coursera", "Đã đạt"),
    ("SQL Basic", "Database", 2025, "HackerRank", "Đã đạt"),
    ("Python for Everybody", "Programming", 2026, "Coursera", "Đã đạt"),
    ("Power BI Data Analyst", "Data Visualization", 2026, "Microsoft", "Đang học"),
], columns=["Chứng chỉ", "Lĩnh vực", "Năm", "Đơn vị cấp", "Trạng thái"])

# project_id -> (trạng thái, ngày bắt đầu, ngày kết thúc). Dự án không có ở đây mặc định là "Hoàn thành".
PROJECT_META = {
    "P01": ("Hoàn thành", "2025-09-01", "2025-10-15"),
    "P02": ("Hoàn thành", "2025-11-01", "2025-12-10"),
}

COMP = pd.DataFrame({  # tự chấm 0-100 theo 3 tiêu chí cho mỗi nhóm năng lực
    "Năng lực": ["Lập trình & xử lý dữ liệu", "Phân tích & khai phá dữ liệu", "Trực quan hóa dữ liệu",
                 "Xây dựng mô hình ML", "Nghiên cứu & giải quyết vấn đề", "Làm việc nhóm & quản lý dự án"],
    "Kiến thức": [80, 70, 75, 50, 65, 60],
    "Thực hành": [85, 75, 80, 45, 60, 70],
    "Sản phẩm": [80, 70, 85, 40, 55, 65],
})
COMP["Điểm tổng hợp"] = COMP[["Kiến thức", "Thực hành", "Sản phẩm"]].mean(axis=1).round(1)

# ---- Gop du lieu thanh bang de loc / ve bieu do ----
_rows = []
for _g, _info in SKILL_GROUPS.items():
    for _sk, (_lvl, _tgt, _d) in _info["skills"].items():
        _s0 = SKILL_START.get(_sk, max(_lvl - 30, 0))
        for _i, _m in enumerate(MONTHS):
            _rows.append((_g, _sk, _m, round(_s0 + (_lvl - _s0) * _i / (len(MONTHS) - 1)), _lvl, _tgt))
SK = pd.DataFrame(_rows, columns=["Nhóm", "Kỹ năng", "Thời điểm", "Mức độ", "Hiện tại", "Mục tiêu"])

PROJ = pd.DataFrame([{
    "Dự án": _p["project_name"], "Lĩnh vực": _p["project_category"], "Công nghệ": _p["technologies"],
    "Thành viên": _p["team_size"],
    "Trạng thái": PROJECT_META.get(_p["project_id"], ("Hoàn thành", None, None))[0],
    "Bắt đầu": PROJECT_META.get(_p["project_id"], (None, None, None))[1],
    "Kết thúc": PROJECT_META.get(_p["project_id"], (None, None, None))[2],
} for _p in projects])
PROJ["Bắt đầu"] = pd.to_datetime(PROJ["Bắt đầu"], errors="coerce")
PROJ["Kết thúc"] = pd.to_datetime(PROJ["Kết thúc"], errors="coerce")


def gpa(df):
    return (df["Điểm"] * df["Tín chỉ"]).sum() / df["Tín chỉ"].sum()


# ---- Bo loc (sidebar). De trong = khong loc ----
HK_ALL = sorted(COURSES["Học kỳ"].unique())
NHOM_ALL = list(SKILL_GROUPS)
LV_ALL = sorted(PROJ["Lĩnh vực"].unique())
TECH_ALL = sorted({t.strip() for x in PROJ["Công nghệ"] for t in x.split(",")})
with st.sidebar:
    st.divider()
    st.subheader("🔎 Bộ lọc Dashboard")
    hk = st.multiselect("Học kỳ", HK_ALL, default=HK_ALL) or HK_ALL
    nhom = st.multiselect("Nhóm kỹ năng", NHOM_ALL, default=NHOM_ALL) or NHOM_ALL
    tg = st.select_slider("Khoảng thời gian kỹ năng", options=MONTHS, value=(MONTHS[0], MONTHS[-1]))
    lv = st.multiselect("Lĩnh vực dự án", LV_ALL, default=LV_ALL) or LV_ALL
    cn = st.multiselect("Công nghệ dự án", TECH_ALL, default=TECH_ALL) or TECH_ALL

tsel = MONTHS[MONTHS.index(tg[0]): MONTHS.index(tg[1]) + 1]
c = COURSES[COURSES["Học kỳ"].isin(hk)]
s = SK[SK["Nhóm"].isin(nhom) & SK["Thời điểm"].isin(tsel)]
P = PROJ[PROJ["Lĩnh vực"].isin(lv) & PROJ["Công nghệ"].apply(lambda x: any(t.strip() in cn for t in x.split(",")))]
passed = c[c["Điểm"] >= 5]
latest = s[s["Thời điểm"] == tsel[-1]]
goal = (latest["Hiện tại"] / latest["Mục tiêu"]).clip(upper=1).mean() * 100

# ---- KPI cards ----
kpis = [
    ("🧠 Tổng số kỹ năng", s["Kỹ năng"].nunique(), "Kỹ năng đã học và tích lũy"),
    ("🚀 Tổng số dự án", len(P), "Dự án đã tham gia / hoàn thành"),
    ("🏅 Tổng số chứng chỉ", int((CERTS["Trạng thái"] == "Đã đạt").sum()), "Chứng chỉ đã đạt được"),
    ("🎓 GPA (hệ 10)", f"{gpa(c):.2f}", "Điểm TB tích lũy theo tín chỉ"),
    ("📚 Số tín chỉ", int(passed["Tín chỉ"].sum()), "Tín chỉ đã hoàn thành (môn đạt)"),
    ("🎯 Hoàn thành mục tiêu", f"{goal:.0f}%", "Mức hiện tại so với mục tiêu kỹ năng"),
]
for _col, (_lab, _val, _desc) in zip(st.columns(6), kpis):
    with _col.container(border=True):
        st.metric(_lab, _val)
        st.caption(_desc)

(tab_skills, tab_radar, tab_projects,
 tab_study, tab_dev, tab_comp, tab_cp) = st.tabs([
    "1. Tổng quan năng lực", "2. Biểu đồ Radar", "3. Dự án",
    "4. Học tập", "5. Phát triển kỹ năng", "6. Nhóm năng lực (Bonus)", "7. Chứng chỉ & Dự án",
])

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


# =============================================================
# LAB 6 - CAC TAB BIEU DO
# =============================================================
with tab_study:
    sem = c.assign(w=c["Điểm"] * c["Tín chỉ"]).groupby("Học kỳ").agg(w=("w", "sum"), tc=("Tín chỉ", "sum"))
    sem["GPA"] = (sem["w"] / sem["tc"]).round(2)
    sem = sem.reset_index()
    a, b = st.columns(2)
    a.plotly_chart(px.bar(sem, x="Học kỳ", y="GPA", text="GPA", title="GPA theo học kỳ"))
    b.plotly_chart(px.line(sem, x="Học kỳ", y="GPA", markers=True, title="Xu hướng GPA"))

    a, b = st.columns(2)
    kq = c["Điểm"].ge(5).map({True: "Đạt", False: "Chưa đạt"}).value_counts().rename_axis("Kết quả").reset_index(name="Số môn")
    a.plotly_chart(px.pie(kq, names="Kết quả", values="Số môn", hole=0.5, title="Tỷ lệ môn đạt / chưa đạt"))
    b.plotly_chart(px.bar(c, x="Môn học", y="Điểm", color="Học kỳ", text="Điểm", title="Điểm từng môn"))
    st.caption(f"Tỷ lệ môn đạt loại tốt (>= 8.0): {(c['Điểm'] >= 8).mean() * 100:.0f}% · "
               f"Môn đạt: {len(passed)} · Môn chưa đạt: {len(c) - len(passed)}")

    pv = c.pivot_table(index="Môn học", columns="Học kỳ", values="Điểm")
    st.plotly_chart(px.imshow(pv, text_auto=True, aspect="auto", color_continuous_scale="RdYlGn",
                              title="Heatmap điểm theo môn học và học kỳ"))

    st.markdown("#### So sánh hai học kỳ")
    x, y = st.columns(2)
    h1 = x.selectbox("Học kỳ A", hk, index=0)
    h2 = y.selectbox("Học kỳ B", hk, index=len(hk) - 1)
    ga, gb = gpa(c[c["Học kỳ"] == h1]), gpa(c[c["Học kỳ"] == h2])
    x.metric(f"GPA {h1}", f"{ga:.2f}")
    y.metric(f"GPA {h2}", f"{gb:.2f}", delta=f"{gb - ga:+.2f}")

with tab_dev:
    a, b = st.columns(2)
    cnt = s.groupby("Nhóm")["Kỹ năng"].nunique().reset_index(name="Số kỹ năng")
    a.plotly_chart(px.bar(cnt, x="Nhóm", y="Số kỹ năng", text="Số kỹ năng", title="Số kỹ năng theo nhóm"))

    g_first = s[s["Thời điểm"] == tsel[0]].groupby("Nhóm")["Mức độ"].mean()
    g_last = s[s["Thời điểm"] == tsel[-1]].groupby("Nhóm")["Mức độ"].mean()
    radar = go.Figure()
    radar.add_trace(go.Scatterpolar(r=g_first.values, theta=g_first.index, fill="toself", name=tsel[0]))
    radar.add_trace(go.Scatterpolar(r=g_last.values, theta=g_last.index, fill="toself", name=tsel[-1]))
    radar.update_layout(title="Radar: mức độ sử dụng theo nhóm", polar=dict(radialaxis=dict(range=[0, 100])))
    b.plotly_chart(radar)

    trend = s.groupby(["Thời điểm", "Nhóm"])["Mức độ"].mean().reset_index()
    st.plotly_chart(px.line(trend, x="Thời điểm", y="Mức độ", color="Nhóm", markers=True,
                            title="Sự phát triển theo nhóm kỹ năng"))
    st.plotly_chart(px.line(s, x="Thời điểm", y="Mức độ", color="Kỹ năng", markers=True,
                            title="Sự phát triển từng kỹ năng"))
    st.plotly_chart(px.bar(latest.sort_values("Mức độ"), x="Mức độ", y="Kỹ năng", color="Nhóm",
                           orientation="h", range_x=[0, 100], title=f"Mức độ từng kỹ năng ({tsel[-1]})"))

    prog = (latest.set_index("Kỹ năng")["Mức độ"] - s[s["Thời điểm"] == tsel[0]].set_index("Kỹ năng")["Mức độ"])
    weak = latest.sort_values("Mức độ").iloc[0]
    st.success(f"📈 Tiến bộ nhiều nhất: **{prog.idxmax()}** (+{prog.max():.0f} điểm từ {tsel[0]} đến {tsel[-1]})")
    st.warning(f"🔧 Cần cải thiện: **{weak['Kỹ năng']}** (hiện {weak['Mức độ']}/100)")

with tab_comp:
    st.caption("Tiêu chí: Kiến thức, Thực hành, Sản phẩm (0-100). Điểm tổng hợp = trung bình 3 tiêu chí.")
    rank = COMP.sort_values("Điểm tổng hợp", ascending=False).reset_index(drop=True)
    rank.index = rank.index + 1
    top3 = rank.head(3)
    for i, (col, (_, r)) in enumerate(zip(st.columns(3), top3.iterrows())):
        with col.container(border=True):
            st.metric(f"🏆 Hạng {i + 1}", r["Năng lực"])
            st.caption(f"Điểm tổng hợp: {r['Điểm tổng hợp']}")
    st.plotly_chart(px.bar(rank.iloc[::-1], x="Điểm tổng hợp", y="Năng lực", orientation="h",
                           text="Điểm tổng hợp", range_x=[0, 100], title="Xếp hạng nhóm năng lực"))
    st.dataframe(rank)
    st.info("✅ Ưu điểm: " + ", ".join(top3["Năng lực"]) + ".")
    st.warning("⚠️ Cần cải thiện: " + ", ".join(rank.tail(2)["Năng lực"]) + ".")

with tab_cp:
    st.markdown("#### Chứng chỉ")
    a, b = st.columns(2)
    a.plotly_chart(px.pie(CERTS, names="Lĩnh vực", hole=0.5, title="Cơ cấu chứng chỉ theo lĩnh vực"))
    by_year = CERTS.groupby("Năm").size().reset_index(name="Số chứng chỉ")
    b.plotly_chart(px.bar(by_year, x="Năm", y="Số chứng chỉ", text="Số chứng chỉ", title="Chứng chỉ theo năm"))
    a, b = st.columns(2)
    by_org = CERTS.groupby("Đơn vị cấp").size().reset_index(name="Số chứng chỉ")
    a.plotly_chart(px.bar(by_org, x="Đơn vị cấp", y="Số chứng chỉ", title="Đơn vị cấp chứng chỉ"))
    b.dataframe(CERTS)

    st.markdown("#### Dự án")
    if P.empty:
        st.info("Không có dự án nào khớp bộ lọc.")
    else:
        a, b = st.columns(2)
        tech = P["Công nghệ"].str.split(",").explode().str.strip().value_counts().rename_axis("Công nghệ").reset_index(name="Số dự án")
        a.plotly_chart(px.bar(tech, x="Công nghệ", y="Số dự án", text="Số dự án", title="Số dự án theo công nghệ"))
        b.plotly_chart(px.pie(P, names="Trạng thái", hole=0.5, title="Dự án theo trạng thái"))
        tl = P.dropna(subset=["Bắt đầu", "Kết thúc"])
        if tl.empty:
            st.caption("Chưa có ngày bắt đầu / kết thúc (điền trong PROJECT_META) nên chưa vẽ timeline.")
        else:
            fig_tl = px.timeline(tl, x_start="Bắt đầu", x_end="Kết thúc", y="Dự án", color="Trạng thái", title="Timeline dự án")
            fig_tl.update_yaxes(autorange="reversed")
            st.plotly_chart(fig_tl)
        st.plotly_chart(px.treemap(P, path=["Lĩnh vực", "Dự án"], values="Thành viên", title="Phân bố dự án theo lĩnh vực"))
