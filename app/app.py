import sys
from pathlib import Path
import streamlit as st

# ==========================
# 1. Fix Path Resolution for Streamlit Cloud
# ==========================
current_dir = Path(__file__).resolve().parent

# Dynamically find the root by checking where the 'src' folder is located
if (current_dir / "src").exists():
    ROOT = current_dir
elif (current_dir.parent / "src").exists():
    ROOT = current_dir.parent
else:
    ROOT = current_dir # Fallback

if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

# ==========================
# 2. Imports from src
# ==========================
from src.data_loader import load_data
from src.business_metrics import calculate_kpis
from src.components import metric_card
from src.visualization import (
    sales_trend,
    monthly_sales,
    holiday_sales
)

# ==========================
# 3. Page Configuration
# ==========================
st.set_page_config(
    page_title="Walmart Sales Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load CSS safely
css_file = ROOT / "assets" / "style.css"
if css_file.exists():
    with open(css_file) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
else:
    st.warning(f"CSS file not found at {css_file}")

# Load data
df = load_data()

# ==========================
# Sidebar
# ==========================
st.sidebar.title("📊 Dashboard Filters")

store = st.sidebar.selectbox(
    "Store",
    ["All"] + sorted(df["Store"].unique().tolist())
)

year = st.sidebar.selectbox(
    "Year",
    ["All"] + sorted(df["Year"].unique().tolist())
)

holiday = st.sidebar.selectbox(
    "Holiday",
    ["All", 0, 1]
)

# Apply Filters
filtered = df.copy()

if store != "All":
    filtered = filtered[filtered["Store"] == store]

if year != "All":
    filtered = filtered[filtered["Year"] == year]

if holiday != "All":
    filtered = filtered[filtered["Holiday_Flag"] == holiday]

# KPI Calculation
kpis = calculate_kpis(filtered)

# ==========================
# Header
# ==========================
left, right = st.columns([5, 1])

with left:
    st.markdown(
        """
        <div class="dashboard-title">
        🛒 Walmart Sales Intelligence Dashboard
        </div>
        """,
        unsafe_allow_html=True,
    )

st.divider()

# ==========================
# KPI Cards
# ==========================
c1, c2, c3, c4, c5 = st.columns(5)

with c1:
    metric_card("💰 Total Sales", f"${kpis['total_sales']:,.0f}")

with c2:
    metric_card("📈 Avg Sales", f"${kpis['average_sales']:,.0f}")

with c3:
    metric_card("🏪 Stores", kpis["stores"])

with c4:
    metric_card("🏆 Best Store", kpis["best_store"])

with c5:
    metric_card("📉 Worst Store", kpis["worst_store"])


# ==========================
# Visualizations (Fixed width parameters)
# ==========================
fig = sales_trend(filtered)
st.plotly_chart(
    fig,
    use_container_width=True
)

left, right = st.columns(2)

with left:
    st.plotly_chart(
        monthly_sales(filtered),
        use_container_width=True
    )

with right:
    st.plotly_chart(
        holiday_sales(filtered),
        use_container_width=True
    )