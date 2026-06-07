from __future__ import annotations

from datetime import datetime
from pathlib import Path
from typing import Any

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle
from reportlab.lib import colors

from app.storage.db import DetectionStore


def create_shift_report(store: DetectionStore, output_dir: str | Path, shift_name: str = "Shift") -> Path:
    output = Path(output_dir)
    output.mkdir(parents=True, exist_ok=True)
    filename = f"visionguard_{shift_name.lower().replace(' ', '_')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
    path = output / filename

    styles = getSampleStyleSheet()
    doc = SimpleDocTemplate(str(path), pagesize=A4)
    summary = store.summary()
    counts = store.counts_by_class()

    story: list[Any] = [
        Paragraph("VisionGuard QI - Shift Quality Report", styles["Title"]),
        Spacer(1, 12),
        Paragraph(f"Shift: {shift_name}", styles["Normal"]),
        Paragraph(f"Generated: {datetime.now().isoformat(timespec='seconds')}", styles["Normal"]),
        Spacer(1, 12),
        Paragraph(f"Total detections: {summary['total_detections']}", styles["Heading2"]),
        Paragraph(f"Average confidence: {summary['avg_confidence']:.2f}", styles["Normal"]),
        Paragraph(f"Latest detection: {summary['latest_detection'] or 'N/A'}", styles["Normal"]),
        Spacer(1, 16),
        Paragraph("Defects By Class", styles["Heading2"]),
    ]

    table_data = [["Defect class", "Count", "Average confidence"]]
    table_data.extend([[row["defect_class"], row["count"], f"{row['avg_confidence']:.2f}"] for row in counts])
    table = Table(table_data, hAlign="LEFT")
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#243b53")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("GRID", (0, 0), (-1, -1), 0.25, colors.grey),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("PADDING", (0, 0), (-1, -1), 6),
            ]
        )
    )
    story.append(table)
    doc.build(story)
    return path

