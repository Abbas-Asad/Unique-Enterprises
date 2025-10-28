import streamlit as st
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle, Spacer, KeepTogether
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
import pendulum
import os

# Page configuration
st.set_page_config(
    page_title="Consignment PDF Generator",
    page_icon="📦",
    layout="wide"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .stButton>button {
        width: 100%;
    }
    </style>
""", unsafe_allow_html=True)

# Header
# st.markdown('<p class="main-header">📦 CONSIGNMENT DETAILS FORM</p>', unsafe_allow_html=True)
# st.markdown("---")

# Function to generate PDF
def generate_pdf(data, filename):
    """Generate PDF with consignment details"""
    try:
        # Create PDF
        doc = SimpleDocTemplate(
            filename,
            pagesize=A4,
            leftMargin=25,
            rightMargin=25,
            topMargin=35,
            bottomMargin=25
        )
        
        # Styles
        styles = getSampleStyleSheet()
        styles.add(ParagraphStyle(
            name='BigTitle',
            fontSize=18,
            leading=22,
            alignment=1,
            spaceAfter=10,
            fontName='Helvetica-Bold'
        ))
        styles.add(ParagraphStyle(
            name='Label',
            fontSize=11,
            leading=16,
            fontName='Helvetica-Bold'
        ))
        styles.add(ParagraphStyle(
            name='Value',
            fontSize=11,
            leading=16,
            fontName='Helvetica'
        ))
        styles.add(ParagraphStyle(
            name='Footer',
            fontSize=11,
            leading=14,
            fontName='Helvetica',
            spaceBefore=10
        ))
        
        elements = []

        # Title
        elements.append(Paragraph("CONSIGNMENT DETAILS", styles["BigTitle"]))
        elements.append(Spacer(1, 10))

        # Table data
        table_data = []
        for field, value in data.items():
            label_cell = Paragraph(f"<b>{field.upper()}</b>", styles["Label"])
            value_cell = Paragraph(value.upper() if value else "", styles["Value"])
            table_data.append([label_cell, value_cell])

        # Table styling
        table = Table(table_data, colWidths=[210, 340])
        table.setStyle(TableStyle([
            ('BOX', (0, 0), (-1, -1), 1.0, colors.black),
            ('INNERGRID', (0, 0), (-1, -1), 0.6, colors.grey),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('LEFTPADDING', (0, 0), (-1, -1), 8),
            ('RIGHTPADDING', (0, 0), (-1, -1), 8),
            ('TOPPADDING', (0, 0), (-1, -1), 9),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 9),
        ]))

        # Footer
        footer_text = """DOCUMENTS ,<br/>
        DO ,<br/>
        DUTY ,<br/>
        EXAMINATION ,<br/>
        ASSESSMENT ,<br/>
        AD.DUTY ,<br/>
        KPT WHARFAGE ,<br/>
        PORT CHARGES ,<br/>
        DELIVERY"""
        
        footer_paragraph = Paragraph(footer_text, styles["Footer"])

        # Keep table + footer on the same page
        elements.append(KeepTogether([table, Spacer(1, 12), footer_paragraph]))

        # Build PDF
        doc.build(elements)
        return True
    except Exception as e:
        st.error(f"Error generating PDF: {str(e)}")
        return False


# ---- Form Layout ----
col1, col2 = st.columns(2)

with col1:
    st.subheader("Basic Information")
    consignee_name = st.selectbox(
        "CONSIGNEE NAME",
        [
            "--select consignee name--",
            "SAEED SONS CORPORATION",
            "PIONEER STEEL CORPORATION",
            "DELTA INDUSTRIAL SUPPLIES",
            "USMAN ENTERPRISES",
            "STAR CORPORATION",
            "AR TRADING COMPANY",
            "BURHANI ENTERPRISES",
            "DOLPHIN CARE",
            "METRON INTERNATIONAL",
            "MS CORPORATION"
        ],
        index=0,
    )

    clearing_agent = st.selectbox(
        "CLEARING AGENT",
        [
            "--select clearing agent--",
            "UNIQUE ENTERPRISES",
            "KHANZADA INTERNATIONAL 1988"
        ],
        index=0,
    )

    vessel_name = st.text_input("VESSEL NAME", placeholder="Enter vessel name")
    # terminal_port = st.text_input("TERMINAL / PORT", placeholder="Enter terminal/port")
    eta = st.date_input("ETA", value=None)
    bl_no = st.text_input("B/L NO.", placeholder="Enter B/L number")
    igm_no = st.text_input("IGM NO.", placeholder="Enter IGM number")

with col2:
    st.subheader("Cargo Details")
    index_no = st.text_input("INDEX NO.", placeholder="Enter index number")
    cargo_type = st.selectbox(
        "CARGO TYPE (FCL / LCL / BULK)",
        ["--select cargo type--", "FCL", "LCL", "BULK"],
        index=0,
    )

    # Terminal / Port comes *after* cargo_type
    if cargo_type == "BULK":
        terminal_port = "KGTL"
        st.text_input("TERMINAL / PORT", value=terminal_port, disabled=True)
    else:
        terminal_port = st.text_input("TERMINAL / PORT", placeholder="Enter terminal/port")

    

    description = st.text_area("DESCRIPTION OF GOODS", height=100)
    hs_code = st.text_input("HS CODE", placeholder="Enter HS Code (e.g. 7304.3900)")

    if cargo_type == "BULK":
        weight = st.text_input("WEIGHT", placeholder="Enter total weight (numbers only)")
        container_no = ""
        gross_weight = ""
        net_weight = ""
    else:
        container_no = st.text_input("CONTAINER NO.", placeholder="Enter container number (e.g. TCLU1234567)")
        gross_weight = st.text_input("GROSS WEIGHT", placeholder="Enter gross weight (numbers only)")
        net_weight = st.text_input("NET WEIGHT", placeholder="Enter net weight (numbers only)")
        weight = ""

    quantity = st.text_input("QUANTITY", placeholder="Enter quantity with type")
    gd_no_date = st.text_input("GD NO & DATE", placeholder="Enter GD number and date")

st.markdown("---")

# Always use default filename
output_filename = "consignment_details.pdf"

# Generate PDF button
col_btn1, col_btn2, col_btn3 = st.columns([1, 2, 1])
with col_btn2:
    generate_button = st.button("🚀 GENERATE PDF", type="primary", use_container_width=True)

# Handle PDF generation
if generate_button:
    # Collect all data (convert to uppercase)
    consignment_data = {
        "CONSIGNEE NAME": consignee_name.upper(),
        "CLEARING AGENT": clearing_agent.upper(),
        "VESSEL NAME": vessel_name.upper(),
        "TERMINAL / PORT": terminal_port.upper(),
        "ETA": pendulum.parse(str(eta)).format("DD-MMM-YY").upper() if eta else "",
        "B/L NO.": bl_no.upper(),
        "IGM NO.": igm_no.upper(),
        "INDEX NO.": index_no.upper(),
        "CARGO TYPE (FCL / LCL / BULK)": cargo_type.upper(),
        "DESCRIPTION OF GOODS": description.upper(),
        "HS CODE": hs_code.upper(),
        **(
    {"WEIGHT": f"{weight.upper()} KG"} if cargo_type == "BULK" else {
        "CONTAINER NO.": container_no.upper(),
        "GROSS WEIGHT": f"{gross_weight.upper()} KG" if gross_weight else "",
        "NET WEIGHT": f"{net_weight.upper()} KG" if net_weight else "",
    }
),

        "QUANTITY": quantity.upper(),
        "GD NO & DATE": gd_no_date.upper(),
    }

    # Generate PDF
    with st.spinner("Generating PDF..."):
        success = generate_pdf(consignment_data, output_filename)

    if success:
        st.success(f"✅ PDF generated successfully!")

        # Download button
        with open(output_filename, "rb") as pdf_file:
            pdf_bytes = pdf_file.read()

        st.download_button(
            label="📥 DOWNLOAD PDF",
            data=pdf_bytes,
            file_name=output_filename,
            mime="application/pdf",
            type="primary",
            use_container_width=True
        )
        # st.balloons()

# Footer
st.markdown("---")
st.markdown(
    "<p style='text-align: center; color: gray; font-size: 0.9rem;'>"
    "📦 CONSIGNMENT PDF GENERATOR | MADE BY ABBAS ASAD"
    "</p>",
    unsafe_allow_html=True
)
