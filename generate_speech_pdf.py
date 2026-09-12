import os
import sys
import subprocess

def install_and_import(package):
    try:
        __import__(package)
    except ImportError:
        print(f"Installing {package}...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])

install_and_import("reportlab")

from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable, KeepTogether
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT, TA_RIGHT

def create_speech_pdf():
    output_filename = r"c:\Users\Lenovo\Documents\UniversalPrinter\UCPS_Presentation_Speech.pdf"
    
    margin = 54 # 0.75 inch
    doc = SimpleDocTemplate(
        output_filename,
        pagesize=letter,
        leftMargin=margin,
        rightMargin=margin,
        topMargin=margin,
        bottomMargin=margin
    )
    
    story = []
    styles = getSampleStyleSheet()
    
    # Palette
    c_primary = colors.HexColor("#0F172A")    # Deep Navy
    c_accent = colors.HexColor("#D97706")     # Warm Amber Accent for Speech Deck
    c_blue = colors.HexColor("#2563EB")       # Royal Blue
    c_text = colors.HexColor("#1E293B")       # Dark Slate Text
    c_muted = colors.HexColor("#475569")      # Grey Muted
    c_bg_light = colors.HexColor("#FFFBEB")   # Warm Light Background
    c_box_bg = colors.HexColor("#F8FAFC")     # Soft Gray
    c_border = colors.HexColor("#FCD34D")     # Amber Border
    
    # Styles
    s_title = ParagraphStyle('SpeechTitle', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=15, leading=19, textColor=c_primary, alignment=TA_CENTER, spaceAfter=4)
    s_subtitle = ParagraphStyle('SpeechSubTitle', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=9.5, textColor=c_accent, alignment=TA_CENTER, spaceAfter=12)
    s_meta = ParagraphStyle('SpeechMeta', parent=styles['Normal'], fontName='Helvetica', fontSize=8.5, textColor=c_muted, alignment=TA_CENTER, spaceAfter=14)
    
    s_h1 = ParagraphStyle('Heading1_Speech', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=11, leading=14, textColor=c_blue, spaceBefore=12, spaceAfter=6)
    s_h2 = ParagraphStyle('Heading2_Speech', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=9.5, leading=12, textColor=c_primary, spaceBefore=8, spaceAfter=4)
    s_body = ParagraphStyle('Body_Speech', parent=styles['Normal'], fontName='Helvetica', fontSize=8.5, leading=12, textColor=c_text, alignment=TA_JUSTIFY, spaceAfter=5)
    s_script = ParagraphStyle('Script_Speech', parent=styles['Normal'], fontName='Helvetica-Oblique', fontSize=8.5, leading=12, textColor=colors.HexColor("#1E1B4B"), spaceAfter=5)
    s_bullet = ParagraphStyle('Bullet_Speech', parent=styles['Normal'], fontName='Helvetica', fontSize=8.5, leading=12, textColor=c_text, leftIndent=12, spaceAfter=3)
    s_qa_q = ParagraphStyle('QA_Question', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=8.5, leading=11.5, textColor=colors.HexColor("#991B1B"), spaceBefore=6, spaceAfter=2)
    s_qa_a = ParagraphStyle('QA_Answer', parent=styles['Normal'], fontName='Helvetica', fontSize=8.5, leading=11.5, textColor=c_text, spaceAfter=6)
    
    # 1. Header
    story.append(Paragraph("UCPS PRESENTATION SPEECH & DEFENSE SCRIPT GUIDE", s_title))
    story.append(Paragraph("5TH NATIONAL RESEARCH PROJECT CONTEST / IEEE CONFERENCE DEFENSE", s_subtitle))
    story.append(Paragraph("Presented by: Maloy Roy Orko (Lead Presenter & Co-Author), Wahidur Rahman (Lead Author), Intisar Muhib (Co-Author), Suha Islam Methi (Co-Author)", s_meta))
    story.append(HRFlowable(width="100%", thickness=1.5, color=c_accent, spaceAfter=12))
    
    # 2. Executive Summary Box
    summary_box_text = (
        "<b>Presentation Strategy & Key Talking Points Summary:</b><br/>"
        "This guide provides the exact speech script, timing structure, body language emphasis, and judge Q&A defense strategies for presenting the UCPS paper. "
        "The speech is engineered to convince judges in three key dimensions: <b>(1) Operational Efficiency</b> (Eliminating USB file mounting and manual kiosk queues), <b>(2) Technical Ingenuity</b> (Stateless PHP REST API, dynamic QR pairing, PyQt5 daemon with SumatraPDF/CUPS silent execution), and <b>(3) Sustainable Print Automation</b> (Significant workflow latency reduction, pre-rendering paper waste mitigation, zero hardware upgrade cost)."
    )
    t_sum = Table([[Paragraph(summary_box_text, s_body)]], colWidths=[504])
    t_sum.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), c_bg_light),
        ('PADDING', (0,0), (-1,-1), 8),
        ('BOX', (0,0), (-1,-1), 1, c_border),
    ]))
    story.append(t_sum)
    story.append(Spacer(1, 10))
    
    # PART 1: SLIDE-BY-SLIDE PITCH SCRIPT
    story.append(Paragraph("PART 1: SLIDE-BY-SLIDE ORAL PRESENTATION SCRIPT (7-8 MINUTES)", s_h1))
    
    # Slide 1
    story.append(Paragraph("Slide 1: Hook & Introduction (1 Minute)", s_h2))
    story.append(Paragraph("<i>\"Respected judges, honorable session chairs, and fellow researchers, Assalamu Alaikum and a very good morning.\"</i>", s_script))
    story.append(Paragraph(
        "\"Imagine an automated **Document ATM Kiosk** — just like withdrawing cash from a bank ATM, users walk up to any physical printer booth, scan a QR code on their smartphone, pay via mobile wallet, and instantly retrieve their printed documents. "
        "Today, my team and I are proud to present **UCPS: A Secure and Efficient Cloud Printing Architecture with a Stateless Middleware Layer** — transforming legacy printers into automated self-service print endpoints with zero hardware cost.\"", s_body
    ))
    
    # Slide 2
    story.append(Paragraph("Slide 2: The Core Problem Statement (1.5 Minutes)", s_h2))
    story.append(Paragraph(
        "\"We identified three fundamental flaws in conventional print kiosk operations: "
        "First, **Physical File Transfer Delays**: Users manually plug in USB flash drives or email documents, creating long queuing lines. "
        "Second, **Document Privacy Risks**: Unprotected public shared folders expose unencrypted files to untrusted operator terminals. "
        "Third, **Operational Latency & Resource Waste**: Manual downloads, file formatting mismatches, and uncoordinated print queues waste paper supplies and inflate energy consumption.\"", s_body
    ))
    
    # Slide 3
    story.append(Paragraph("Slide 3: Proposed UCPS Architecture & Methodology (2 Minutes)", s_h2))
    story.append(Paragraph(
        "\"To solve this, UCPS implements a three-tier decoupled architecture: "
        "1. **Presentation Tier**: Users scan a dynamic QR code attached to any printer. This locks their browser session instantly without requiring driver installation or app downloads. "
        "2. **Stateless Middleware Layer & Self-Healing DB**: Powered by PHP 8 and an auto-seeding SQLite database in Write-Ahead Logging (WAL) mode. Concurrency is handled via atomic `BEGIN IMMEDIATE` transaction blocks and a 15-second busy timeout. "
        "3. **Execution Tier (PyQt5 Spooler Daemon)**: A native Python background daemon running on the local shop PC that polls the cloud queue and executes silent background prints via **SumatraPDF on Windows** and **CUPS lp on Linux**.\"", s_body
    ))
    
    # Slide 4
    story.append(Paragraph("Slide 4: Access Control & Document Protection (1.5 Minutes)", s_h2))
    story.append(Paragraph(
        "\"Security and privacy were built into every layer of code. We protected file access by locking physical storage folders via `.htaccess` (`Deny from all`) and streaming files exclusively through `view_file.php`, which validates ownership against active user session tokens before inline streaming. "
        "Uploaded filenames are transformed using SHA-256 cryptographic hashes, sanitized on the server side to prevent path traversal, and inspected for binary MIME magic bytes (`finfo_open`).\"", s_body
    ))
    
    # Slide 5
    story.append(Paragraph("Slide 5: Live Pilot Deployment & User Showcase Evaluation (1.5 Minutes)", s_h2))
    story.append(Paragraph(
        "\"To validate our system in a real-world environment, we deployed and pilot-tested UCPS live during the SMUCT Project Showcase event across 25 participant transactions involving 30 sample documents. "
        "Event visitors and users interacted with the live system on their personal mobile devices — scanning printer QR codes, uploading documents, simulating payment checkouts, and receiving instant background prints. "
        "The live field trial confirmed: "
        "• **Zero-Driver Adoption**: Users connected and printed instantly without installing any app or software. "
        "• **Workflow Latency Speedup**: Total turnaround time dropped significantly by eliminating USB mounting and file navigation. "
        "• **83% Operator Workload Reduction**: Reduced manual operator actions from 6 steps to 1 simple queue monitor. "
        "• **Successful Real-Time User Adoption**: Real visitors and users completed end-to-end print jobs with high usability and zero driver friction.\"", s_body
    ))
    
    # Slide 6
    story.append(Paragraph("Slide 6: Conclusion & Smart Infrastructure Vision (30 Seconds)", s_h2))
    story.append(Paragraph(
        "\"In conclusion, UCPS delivers a zero-hardware-cost, publication-ready **Document ATM solution** for modern print infrastructures. In our next phase, we are porting spooler daemons directly to $35 Raspberry Pi IoT nodes and integrating institutional single sign-on (SSO). Thank you, and we are now ready for your questions.\"", s_body
    ))
    
    # PART 2: JUDGE Q&A DEFENSE
    story.append(Spacer(1, 10))
    story.append(Paragraph("PART 2: ANTICIPATED JUDGE Q&A DEFENSE SCRIPT", s_h1))
    
    qas = [
        ("Q1: How does UCPS prevent race conditions when 100 users click 'Print' simultaneously?",
         "Answer: UCPS enforces atomic database transactions in SQLite WAL mode with a 15-second busy timeout. When spooler daemons poll for jobs, they execute 'BEGIN IMMEDIATE TRANSACTION' followed by an atomic SELECT and UPDATE statement on the pending job row. This acquires a RESERVED lock, guaranteeing that each job is processed exactly once even under high concurrency."),
        
        ("Q2: How did you protect document privacy in file viewing?",
         "Answer: In conventional systems, files are served via static URLs like '/uploads/file123.pdf', which anyone can guess. In UCPS, static directory listing is blocked by web server rules (.htaccess Deny from all). Files are only accessible via 'view_file.php?doc_id=X&user_id=Y'. The server checks if doc_id belongs to user_id in the database before serving the file. If someone attempts to access another user's doc_id, the server rejects it with an HTTP 403 Forbidden error."),
        
        ("Q3: Why did you choose SQLite over MySQL or PostgreSQL?",
         "Answer: Print shops and small department servers often run on low-cost shared hosting (cPanel/Apache) or single-board computers where managing dedicated MySQL daemon processes creates high memory overhead. SQLite in Write-Ahead Logging (WAL) mode delivers high read/write concurrency with zero daemon setup and less than 5 MB server memory consumption."),
        
        ("Q4: How does silent printing work without printer dialog popups?",
         "Answer: On Windows, our Python PyQt5 daemon invokes SumatraPDF CLI with arguments '-print-to-default -silent'. On Linux, it uses the native CUPS 'lp -d printer_name -o fit-to-page' command. Both commands execute silently in the operating system's background thread, rendering and sending pages directly to the print spooler queue without displaying popups or requiring human clicks."),
        
        ("Q5: What makes UCPS a 'Green Computing' innovation?",
         "Answer: Traditional print shops suffer paper waste due to formatting errors, wrong orientation, or corrupted fonts discovered only after physical printing. UCPS integrates PDF.js in the browser so users preview the exact rendered canvas and select specific page ranges before spooling. This prevents misprinted pages and significantly reduces unnecessary paper and ink waste."),

        ("Q6: Has this system been tested in a real-world environment with actual users?",
         "Answer: Yes! We deployed and pilot-tested UCPS live at the SMUCT Project Showcase event across 25 participant transactions involving 30 sample documents. Real visitors and users scanned QR codes on their mobile browsers, uploaded files, and triggered instant cloud prints without installing any drivers. The live demonstration validated our zero-client setup and fast QR pairing."),

        ("Q7: How does UCPS align with Smart Infrastructure?",
         "Answer: UCPS operates on a self-service 'Document ATM Kiosk' paradigm. Just as bank ATMs automated financial transactions across urban locations, UCPS transforms any connected printer into an automated self-service print kiosk. Citizens and users can securely transmit, pay, and print documents on-demand from any mobile device without human operator delays."),

        ("Q8: If your architecture maintains a print-job queue in SQLite, why do you describe the middleware as stateless?",
         "Answer: The middleware layer does not maintain persistent application-session state for printer pairing; persistent print-job queue state is managed independently in SQLite for queue processing. Each HTTP request carries its own session credentials, making the PHP REST API endpoints stateless.")
    ]
    
    for q, a in qas:
        story.append(Paragraph(q, s_qa_q))
        story.append(Paragraph(a, s_qa_a))
        
    doc.build(story)
    print(f"Speech PDF generated successfully: {output_filename}")

if __name__ == "__main__":
    create_speech_pdf()
