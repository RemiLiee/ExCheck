from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from datetime import datetime

def generate_motor_pdf(data, result, rule_version, filename):
    doc = SimpleDocTemplate(filename, pagesize=A4)
    styles = getSampleStyleSheet()
    story = []

    # Logo section
    logo_style = ParagraphStyle(
        'LogoStyle',
        parent=styles['Heading1'],
        fontSize=28,
        textColor=colors.HexColor('#1a5490'),
        spaceAfter=6,
        alignment=1,  # Center alignment
        fontName='Helvetica-Bold'
    )
    
    subtitle_style = ParagraphStyle(
        'SubtitleStyle',
        parent=styles['Normal'],
        fontSize=10,
        textColor=colors.HexColor('#666666'),
        spaceAfter=20,
        alignment=1,  # Center alignment
        fontName='Helvetica'
    )

    story.append(Paragraph("ExCheck", logo_style))
    story.append(Paragraph("Ex Compliance Assessment Tool", subtitle_style))
    story.append(Spacer(1, 12))
    
    # Add a line separator
    story.append(HRFlowable(width="100%", thickness=2, color=colors.HexColor('#1a5490'), spaceAfter=15))
    story.append(Spacer(1, 12))

    story.append(Paragraph("<b>Ex Equipment Compliance Assessment</b>", styles["Title"]))
    story.append(Spacer(1, 12))

    story.append(Paragraph(f"<b>Equipment:</b> Electric motor", styles["Normal"]))
    story.append(Paragraph(f"<b>Zone:</b> {data['zone']}", styles["Normal"]))
    story.append(Paragraph(f"<b>Protection method:</b> {data['protection']}", styles["Normal"]))
    story.append(Paragraph(f"<b>Temperature class:</b> {data['temperature_class']}", styles["Normal"]))
    story.append(Paragraph(f"<b>Gas group:</b> {data['gas_group']}", styles["Normal"]))
    story.append(Spacer(1, 12))

    status_text = "COMPLIANT" if result == "OK" else "NOT COMPLIANT"
    story.append(Paragraph(f"<b>Result:</b> {status_text}", styles["Heading2"]))
    story.append(Spacer(1, 12))

    story.append(Paragraph("<b>Basis for assessment:</b>", styles["Normal"]))
    story.append(Paragraph("IEC 60079-14 (Installation of electrical equipment)", styles["Normal"]))
    story.append(Spacer(1, 12))

    story.append(Paragraph(f"<b>Rule set version:</b> {rule_version}", styles["Normal"]))
    story.append(Paragraph(f"<b>Assessment date:</b> {datetime.now().strftime('%Y-%m-%d')}", styles["Normal"]))
    story.append(Spacer(1, 20))

    story.append(Paragraph(
        "<i>This assessment is provided as decision support only. "
        "Final responsibility for compliance with applicable regulations "
        "remains with the operating company.</i>",
        styles["Normal"]
    ))

    doc.build(story)

