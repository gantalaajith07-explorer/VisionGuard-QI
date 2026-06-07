from __future__ import annotations

from collections import Counter

try:
    import streamlit as st
except ImportError as exc:
    raise RuntimeError("Streamlit is not installed. Install with: pip install -r requirements.txt") from exc

from app.detection.synthetic import generate_demo_events
from app.storage.db import DetectionStore
from app.storage.reports import create_shift_report
from app.utils.config import ensure_runtime_dirs, load_config


config = load_config()
ensure_runtime_dirs(config)
store = DetectionStore(config.database_path)

st.set_page_config(page_title="VisionGuard QI", layout="wide")
st.title("VisionGuard QI")

with st.sidebar:
    st.header("Line Controls")
    line_id = st.text_input("Line ID", config.line_id)
    threshold = st.slider("Defects/min alert threshold", 0.0, 50.0, config.defect_rate_threshold, 0.5)
    demo_count = st.number_input("Demo events to seed", min_value=1, max_value=200, value=25)
    if st.button("Seed demo detections"):
        for event in generate_demo_events(int(demo_count), line_id=line_id):
            store.insert_detection(event)
        st.success("Demo detections added")
    if st.button("Export shift report"):
        report = create_shift_report(store, config.report_dir, "Current Shift")
        st.success(f"Report generated: {report}")

summary = store.summary()
counts = store.counts_by_class()
detections = store.list_detections(limit=200, line_id=line_id or None)

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total detections", summary["total_detections"])
col2.metric("Average confidence", f"{summary['avg_confidence']:.2f}")
top_class = counts[0]["defect_class"] if counts else "N/A"
col3.metric("Top defect", top_class)
defects_per_min = min(float(summary["total_detections"]), 999.0)
col4.metric("Defects/min", f"{defects_per_min:.1f}")

if defects_per_min >= threshold and summary["total_detections"] > 0:
    st.error("Defect rate is above the configured threshold.")

left, right = st.columns([2, 1])
with left:
    st.subheader("Detection History")
    st.dataframe(detections, use_container_width=True, hide_index=True)

with right:
    st.subheader("Defects By Class")
    st.dataframe(counts, use_container_width=True, hide_index=True)

st.subheader("Shift Trend")
if detections:
    trend = Counter(item["timestamp"][:13] for item in detections)
    chart_data = [{"hour": key, "detections": value} for key, value in sorted(trend.items())]
    st.bar_chart(chart_data, x="hour", y="detections")
else:
    st.info("No detections yet. Seed demo detections or run live detection.")

