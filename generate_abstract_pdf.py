import os
import sys
import subprocess

def install_and_import(package):
    try:
        __import__(package)
    except ImportError:
        print(f"Installing {package}...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])

# Ensure reportlab is installed
install_and_import("reportlab")

from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT

def generate_pdf():
    pdf_filename = "c:\\Users\\Lenovo\\Documents\\UniversalPrinter\\UCPS_Abstract.pdf"
    
    # Page setup - 0.75 in margins (54 points)
    margin = 54
    doc = SimpleDocTemplate(
        pdf_filename,
        pagesize=letter,
        leftMargin=margin,
        rightMargin=margin,
        topMargin=margin,
        bottomMargin=margin
    )
    
    story = []
    
    # Colors - Premium Sleek Palette
    primary_color = colors.HexColor("#0D1117") # Deep Dark Blue/Black
    accent_color = colors.HexColor("#2563EB")  # Royal Accent Blue
    text_color = colors.HexColor("#1F2937")    # Dark Charcoal
    muted_color = colors.HexColor("#4B5563")   # Slate Grey
    bg_light = colors.HexColor("#F3F4F6")      # Light Grey
    border_color = colors.HexColor("#E5E7EB")  # Border Grey
    
    styles = getSampleStyleSheet()
    
    # Custom Styles for High Visual Quality
    style_contest = ParagraphStyle(
        'ContestHeader',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10,
        textColor=accent_color,
        alignment=TA_CENTER,
        spaceAfter=3
    )
    
    style_contest_sub = ParagraphStyle(
        'ContestSubHeader',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8,
        textColor=muted_color,
        alignment=TA_CENTER,
        spaceAfter=12
    )
    
    style_title = ParagraphStyle(
        'PaperTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=14,
        textColor=primary_color,
        alignment=TA_CENTER,
        leading=18,
        spaceAfter=15
    )
    
    style_authors = ParagraphStyle(
        'Authors',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10,
        textColor=text_color,
        alignment=TA_CENTER,
        spaceAfter=4
    )
    
    style_affiliation = ParagraphStyle(
        'Affiliation',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        textColor=muted_color,
        alignment=TA_CENTER,
        spaceAfter=2
    )
    
    style_meta_label = ParagraphStyle(
        'MetaLabel',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8.5,
        textColor=primary_color
    )
    
    style_meta_value = ParagraphStyle(
        'MetaValue',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        textColor=muted_color
    )
    
    style_abstract_title = ParagraphStyle(
        'AbstractTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=11,
        textColor=primary_color,
        alignment=TA_LEFT,
        spaceAfter=8,
        spaceBefore=12
    )
    
    style_body = ParagraphStyle(
        'AbstractBody',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9.5,
        leading=14,
        textColor=text_color,
        alignment=TA_JUSTIFY,
        spaceAfter=8
    )
    
    style_keywords = ParagraphStyle(
        'Keywords',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=13,
        textColor=text_color,
        alignment=TA_LEFT,
        spaceBefore=10
    )

    # 1. Contest Header
    story.append(Paragraph("5TH NATIONAL RESEARCH PROJECT CONTEST - 2026", style_contest))
    story.append(Paragraph("BUP RESEARCH SOCIETY PRESENTS", style_contest_sub))
    story.append(HRFlowable(width="100%", thickness=1, color=border_color, spaceAfter=15))
    
    # 2. Title
    story.append(Paragraph("UCPS: A Secure and Efficient Cloud Printing Architecture with a Stateless Middleware Layer", style_title))
    story.append(Spacer(1, 2))
    
    # 3. Authors & Affiliation
    story.append(Paragraph("Wahidur Rahman*, Maloy Roy Orko**, Intisar Muhib*, Suha Islam Methi*", style_authors))
    story.append(Paragraph("Department of Computer Science & Engineering, East West University (EWU)", style_affiliation))
    story.append(Paragraph("Emails: {2026-2-60-046, 2026-2-60-462, 2026-2-60-239, 2026-2-60-266}@std.ewubd.edu", style_affiliation))
    story.append(Paragraph("(*Authors / Co-Authors, **Lead Presenter & Co-Author)", style_affiliation))
    story.append(Spacer(1, 10))
    
    # 4. Metadata Box (Category & Theme)
    meta_data = [
        [Paragraph("Submission Category:", style_meta_label), Paragraph("Category 1: Research in Science, Engineering and Technology", style_meta_value)],
        [Paragraph("Sub-category Theme:", style_meta_label), Paragraph("Smart Cities, Green Architecture, and Sustainable Infrastructure", style_meta_value)]
    ]
    t = Table(meta_data, colWidths=[120, 384])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), bg_light),
        ('PADDING', (0,0), (-1,-1), 8),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('LINELEFT', (0,0), (0,-1), 4, accent_color),
        ('LINEBELOW', (0,0), (-1,-1), 0.5, border_color),
        ('LINEABOVE', (0,0), (-1,-1), 0.5, border_color),
        ('LINERIGHT', (0,0), (-1,-1), 0.5, border_color),
    ]))
    story.append(t)
    story.append(Spacer(1, 10))
    
    # 5. Abstract Section
    story.append(Paragraph("Abstract", style_abstract_title))
    
    abstract_text_1 = (
        "Document printing remains an essential operational service in educational, municipal, and commercial print environments. "
        "However, traditional workflows are manual, inefficient, and fragmented, relying on physical USB drives or email attachments. "
        "This creates interaction latency, increases user wait times, and places significant operational burdens on print operators. "
        "This research introduces the Universal Cloud Print System (UCPS), a centralized, hardware-independent middleware featuring a stateless middleware layer "
        "designed to transition legacy printing networks into secure, automated digital print kiosks. The primary objective is to build a low-cost, cloud-based platform "
        "operating on a self-service Document ATM Kiosk paradigm that automates printing processes while ensuring robust user privacy and zero hardware upgrades."
    )
    
    abstract_text_2 = (
        "The methodology utilizes a dual-portal client-server architecture. Users securely scan a location-specific QR code "
        "to pair their active session with a physical printer, uploading files via a secure HTTPS connection. The backend "
        "features a multi-stage validation pipeline: verifying MIME types, generating SHA-256 filename hashes with server-side path sanitization to prevent "
        "path traversal, and storing spooled files in a temporary queue. A Python daemon client runs on the printer-host "
        "computer, polling the server and executing silent print commands natively via OS spoolers (SumatraPDF/CUPS) before "
        "immediately deleting the file to maintain data privacy."
    )
    
    abstract_text_3 = (
        "Field pilot evaluation during the SMUCT Project Showcase demonstrated successful real-time user interaction with the proposed workflow. "
        "The user interaction steps were reduced from 5 to 2 steps, and operator manual actions decreased from 6 to 1 step. "
        "In conclusion, UCPS offers a secure, low-latency, and cost-effective cloud printing solution. It resolves operational queue bottlenecks and file access privacy concerns, "
        "making it ideal for academic institutions, public libraries, and commercial print shops with potential applications in smart-city digital services."
    )
    
    story.append(Paragraph(abstract_text_1, style_body))
    story.append(Paragraph(abstract_text_2, style_body))
    story.append(Paragraph(abstract_text_3, style_body))
    
    # 6. Keywords
    story.append(HRFlowable(width="100%", thickness=0.5, color=border_color, spaceBefore=10, spaceAfter=8))
    kw_para = Paragraph("<b>Keywords:</b> <i>Cloud Printing, Smart Infrastructure, Document ATM Kiosk, Green Computing, Access Control, QR-Code Pairing, Spooler Daemon.</i>", style_keywords)
    story.append(kw_para)
    
    # Build Document
    doc.build(story)
    print(f"PDF generated successfully: {pdf_filename}")

if __name__ == "__main__":
    generate_pdf()
