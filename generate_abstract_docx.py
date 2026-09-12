import os
import sys
import subprocess

def install_and_import(package):
    try:
        __import__(package)
    except ImportError:
        print(f"Installing {package}...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])

# Ensure python-docx is installed
install_and_import("docx")

from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

def set_font(run, name="Arial", size_pt=9.5, color=None, bold=False, italic=False):
    run.font.name = name
    run.font.size = Pt(size_pt)
    if color:
        run.font.color.rgb = color
    run.bold = bold
    run.italic = italic

def set_cell_background(cell, color_hex):
    shading_elm = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading_elm)

def set_cell_margins(cell, top=160, bottom=160, left=160, right=160):
    # 8pt padding = 160 dxa (1pt = 20 dxa)
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def set_cell_borders(cell, top=None, bottom=None, left=None, right=None):
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = OxmlElement('w:tcBorders')
    
    borders = {'top': top, 'bottom': bottom, 'left': left, 'right': right}
    for border_name, border_props in borders.items():
        if border_props:
            b_elm = OxmlElement(f'w:{border_name}')
            b_elm.set(qn('w:val'), border_props.get('val', 'single'))
            b_elm.set(qn('w:sz'), str(border_props.get('sz', '4')))
            b_elm.set(qn('w:space'), '0')
            b_elm.set(qn('w:color'), border_props.get('color', 'auto'))
            tcBorders.append(b_elm)
        else:
            b_elm = OxmlElement(f'w:{border_name}')
            b_elm.set(qn('w:val'), 'none')
            tcBorders.append(b_elm)
            
    tcPr.append(tcBorders)

def generate_docx():
    docx_filename = "c:\\Users\\Lenovo\\Documents\\UniversalPrinter\\UCPS_Abstract.docx"
    doc = Document()

    # Colors
    COLOR_PRIMARY = RGBColor(13, 17, 23)     # #0D1117 (Deep Black)
    COLOR_ACCENT = RGBColor(37, 99, 235)     # #2563EB (Royal Blue)
    COLOR_TEXT = RGBColor(31, 41, 55)        # #1F2937 (Charcoal)
    COLOR_MUTED = RGBColor(75, 85, 99)       # #4B5563 (Slate Grey)
    HEX_BG_LIGHT = "F3F4F6"
    HEX_BORDER_COLOR = "E5E7EB"

    # Set page margins to 0.75" (54 pt)
    for section in doc.sections:
        section.top_margin = Inches(0.75)
        section.bottom_margin = Inches(0.75)
        section.left_margin = Inches(0.75)
        section.right_margin = Inches(0.75)

    # 1. Contest Header
    p_header1 = doc.add_paragraph()
    p_header1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_h1 = p_header1.add_run("5TH NATIONAL RESEARCH PROJECT CONTEST - 2026")
    set_font(r_h1, "Arial", 10, COLOR_ACCENT, bold=True)
    p_header1.paragraph_format.space_before = Pt(0)
    p_header1.paragraph_format.space_after = Pt(2)

    p_header2 = doc.add_paragraph()
    p_header2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_h2 = p_header2.add_run("BUP RESEARCH SOCIETY PRESENTS")
    set_font(r_h2, "Arial", 8, COLOR_MUTED, bold=True)
    p_header2.paragraph_format.space_before = Pt(0)
    p_header2.paragraph_format.space_after = Pt(8)

    # Horizontal Rule after Header
    p_hr = doc.add_paragraph()
    p_hr.paragraph_format.space_before = Pt(0)
    p_hr.paragraph_format.space_after = Pt(12)
    pBdr = parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="6" w:space="1" w:color="{HEX_BORDER_COLOR}"/></w:pBdr>')
    p_hr._p.get_or_add_pPr().append(pBdr)

    # 2. Title
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_title = p_title.add_run("Universal Cloud Print System (UCPS): A Secure and Scalable Cloud-Based Solution for Modernizing Legacy Academic Printing Workflows")
    set_font(r_title, "Arial", 14, COLOR_PRIMARY, bold=True)
    p_title.paragraph_format.space_before = Pt(0)
    p_title.paragraph_format.space_after = Pt(10)
    p_title.paragraph_format.line_spacing = 1.15

    # 3. Authors & Affiliation
    p_authors = doc.add_paragraph()
    p_authors.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_authors = p_authors.add_run("Wahidur Rahman*, Maloy Roy Orko**, Intisar Muhib**, Suha Islam Methi**")
    set_font(r_authors, "Arial", 10, COLOR_TEXT, bold=True)
    p_authors.paragraph_format.space_before = Pt(0)
    p_authors.paragraph_format.space_after = Pt(2)

    p_aff = doc.add_paragraph()
    p_aff.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_aff = p_aff.add_run("Department of Computer Science & Engineering, East West University (EWU)")
    set_font(r_aff, "Arial", 9, COLOR_MUTED)
    p_aff.paragraph_format.space_before = Pt(0)
    p_aff.paragraph_format.space_after = Pt(2)

    p_emails = doc.add_paragraph()
    p_emails.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_emails = p_emails.add_run("Emails: {2026-2-60-046, 2026-2-60-462, 2026-2-60-239, 2026-2-60-266}@std.ewubd.edu")
    set_font(r_emails, "Arial", 9, COLOR_MUTED)
    p_emails.paragraph_format.space_before = Pt(0)
    p_emails.paragraph_format.space_after = Pt(2)

    p_footnote = doc.add_paragraph()
    p_footnote.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_footnote = p_footnote.add_run("(*Primary Author & Presenter, **Co-Authors)")
    set_font(r_footnote, "Arial", 9, COLOR_MUTED)
    p_footnote.paragraph_format.space_before = Pt(0)
    p_footnote.paragraph_format.space_after = Pt(12)

    # 4. Metadata Box (Table)
    table_meta = doc.add_table(rows=2, cols=2)
    table_meta.alignment = WD_TABLE_ALIGNMENT.CENTER
    
    # Total width is 7.0 inches. Let's make col 1 1.7" and col 2 5.3".
    col_widths = [Inches(1.7), Inches(5.3)]
    
    border_thin = {"val": "single", "sz": "4", "color": HEX_BORDER_COLOR}
    border_thick_accent = {"val": "single", "sz": "32", "color": "2563EB"} # sz=32 is 4pt

    meta_items = [
        ("Submission Category:", "Category 1: Research in Science, Engineering and Technology"),
        ("Sub-category Theme:", "Smart Cities, Green Architecture, and Sustainable Infrastructure")
    ]

    for row_idx, (label, val) in enumerate(meta_items):
        row = table_meta.rows[row_idx]
        
        # Left cell (Label)
        cell_lbl = row.cells[0]
        cell_lbl.width = col_widths[0]
        set_cell_background(cell_lbl, HEX_BG_LIGHT)
        set_cell_margins(cell_lbl, top=160, bottom=160, left=160, right=160)
        # Apply borders: Left has thick accent, top/bottom/right have thin
        set_cell_borders(cell_lbl, top=border_thin, bottom=border_thin, left=border_thick_accent, right=None)
        
        p_lbl = cell_lbl.paragraphs[0]
        p_lbl.paragraph_format.space_before = Pt(0)
        p_lbl.paragraph_format.space_after = Pt(0)
        r_lbl = p_lbl.add_run(label)
        set_font(r_lbl, "Arial", 8.5, COLOR_PRIMARY, bold=True)
        
        # Right cell (Value)
        cell_val = row.cells[1]
        cell_val.width = col_widths[1]
        set_cell_background(cell_val, HEX_BG_LIGHT)
        set_cell_margins(cell_val, top=160, bottom=160, left=160, right=160)
        # Apply borders: top/bottom/right have thin
        set_cell_borders(cell_val, top=border_thin, bottom=border_thin, left=None, right=border_thin)
        
        p_val = cell_val.paragraphs[0]
        p_val.paragraph_format.space_before = Pt(0)
        p_val.paragraph_format.space_after = Pt(0)
        r_val = p_val.add_run(val)
        set_font(r_val, "Arial", 8.5, COLOR_MUTED)

    # Spacer after table
    p_space = doc.add_paragraph()
    p_space.paragraph_format.space_before = Pt(0)
    p_space.paragraph_format.space_after = Pt(10)

    # 5. Abstract Section Heading
    p_abs_h = doc.add_paragraph()
    r_abs_h = p_abs_h.add_run("Abstract")
    set_font(r_abs_h, "Arial", 11, COLOR_PRIMARY, bold=True)
    p_abs_h.paragraph_format.space_before = Pt(12)
    p_abs_h.paragraph_format.space_after = Pt(8)

    # Abstract Paragraphs
    abstract_text_1 = (
        "Document printing remains a core administrative and educational necessity in modern academic environments. "
        "However, traditional workflows are manual, inefficient, and fragmented, relying on insecure channels like USB drives, "
        "social media, or email. This compromises document privacy, increases user wait times, and places significant operational "
        "burdens on print operators. This research introduces the Universal Cloud Print System (UCPS), a centralized, "
        "hardware-independent middleware designed to transition legacy printing networks into secure, smart IoT-like systems. "
        "The primary objective is to build a stateless, cloud-based platform that automates printing processes while ensuring "
        "robust user privacy and zero hardware upgrades."
    )
    
    abstract_text_2 = (
        "The methodology utilizes a dual-portal client-server architecture. Users securely scan a location-specific QR code "
        "to pair their active session with a physical printer, uploading files via a secure HTTPS connection. The backend "
        "features a multi-stage validation pipeline: verifying MIME types, generating randomized filename hashes to prevent "
        "directory traversal, and storing spooled files in a temporary FIFO queue. A Python daemon client runs on the printer-host "
        "computer, polling the server and executing silent print commands natively via OS spoolers (SumatraPDF/CUPS) before "
        "immediately deleting the file to maintain data privacy."
    )
    
    abstract_text_3 = (
        "Quantitative evaluation in a campus environment demonstrates significant efficiency gains. The user workflow was "
        "reduced by 60% (from 5 to 2 steps), and operator manual actions decreased by 83% (from 6 to 1 step). Average document "
        "transmission and processing times fell from 120–180 seconds to 15–30 seconds. In conclusion, UCPS offers a highly "
        "secure, low-latency, and cost-effective cloud printing solution. It resolves critical security vulnerabilities and queue "
        "bottlenecks, making it ideal for academic institutions, libraries, and commercial print shops transitioning to digital-first "
        "infrastructure."
    )

    for text in [abstract_text_1, abstract_text_2, abstract_text_3]:
        p_body = doc.add_paragraph()
        p_body.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p_body.paragraph_format.space_before = Pt(0)
        p_body.paragraph_format.space_after = Pt(8)
        p_body.paragraph_format.line_spacing = 1.15
        r_body = p_body.add_run(text)
        set_font(r_body, "Arial", 9.5, COLOR_TEXT)

    # 6. Keywords Section
    # Horizontal Rule before Keywords
    p_kw_hr = doc.add_paragraph()
    p_kw_hr.paragraph_format.space_before = Pt(8)
    p_kw_hr.paragraph_format.space_after = Pt(8)
    pBdr_kw = parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="4" w:space="1" w:color="{HEX_BORDER_COLOR}"/></w:pBdr>')
    p_kw_hr._p.get_or_add_pPr().append(pBdr_kw)

    p_kw = doc.add_paragraph()
    p_kw.paragraph_format.space_before = Pt(4)
    p_kw.paragraph_format.space_after = Pt(0)
    
    r_kw_lbl = p_kw.add_run("Keywords: ")
    set_font(r_kw_lbl, "Arial", 9, COLOR_TEXT, bold=True)
    
    r_kw_vals = p_kw.add_run("Cloud Printing, Smart Printer, QR Code, Queue Management, Document Security, FIFO Scheduler.")
    set_font(r_kw_vals, "Arial", 9, COLOR_TEXT, italic=True)

    try:
        doc.save(docx_filename)
        print(f"Word Document generated successfully: {docx_filename}")
    except PermissionError:
        fallback_filename = "c:\\Users\\Lenovo\\Documents\\UniversalPrinter\\UCPS_Abstract_updated.docx"
        doc.save(fallback_filename)
        print(f"Original file was locked. Word Document saved to: {fallback_filename}")

if __name__ == "__main__":
    generate_docx()
