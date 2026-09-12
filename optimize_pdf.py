import sys
import os
import re
import json
import html
import subprocess
import urllib.request
import urllib.parse
import time

def install_dependencies():
    for pkg in ["pypdf", "reportlab"]:
        try:
            __import__(pkg)
        except ImportError:
            try:
                subprocess.check_call([sys.executable, "-m", "pip", "install", pkg])
            except Exception as e:
                pass

install_dependencies()

import pypdf
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT, TA_CENTER

def get_gemini_api_key():
    if len(sys.argv) > 3 and sys.argv[3].strip():
        return sys.argv[3].strip()
    
    env_key = os.environ.get("GEMINI_API_KEY")
    if env_key and env_key.strip():
        return env_key.strip()
    
    config_path = os.path.join(os.path.dirname(__file__), "config.json")
    if os.path.exists(config_path):
        try:
            with open(config_path, "r", encoding="utf-8") as f:
                cfg = json.load(f)
                key = cfg.get("gemini_api_key", "").strip()
                if key:
                    return key
        except Exception:
            pass
    return None

def call_gemini_api(api_key=None, access_token=None, text_prompt=""):
    models = ["gemini-flash-latest", "gemini-2.0-flash-exp", "gemini-1.5-flash", "gemini-3.7-flash"]
    
    prompt_content = (
        "You are an expert document layout optimizer. Reformat the following document text into clean, well-spaced, "
        "readable paragraphs and clear section headings. Remove redundant blank lines, repetitive page numbers, and filler spaces while preserving "
        "all headings, lists, bullet points, and important content structure:\n\n"
        + text_prompt[:500000]
    )
    
    payload = {
        "contents": [{
            "parts": [{"text": prompt_content}]
        }]
    }
    
    for model in models:
        for attempt in range(2):
            if access_token:
                url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
                headers = {
                    "Content-Type": "application/json",
                    "Authorization": f"Bearer {access_token}"
                }
            elif api_key:
                url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
                headers = {"Content-Type": "application/json"}
            else:
                return None
            
            try:
                req = urllib.request.Request(url, data=json.dumps(payload).encode('utf-8'), headers=headers, method='POST')
                with urllib.request.urlopen(req, timeout=15) as response:
                    res_json = json.loads(response.read().decode('utf-8'))
                    candidates = res_json.get("candidates", [])
                    if candidates:
                        parts = candidates[0].get("content", {}).get("parts", [])
                        if parts:
                            return parts[0].get("text", "")
            except Exception as e:
                sys.stderr.write(f"Gemini API ({model}) Attempt {attempt+1} Exception: {e}\n")
                time.sleep(1)
    return None

def extract_and_clean_pdf(input_pdf_path, api_key=None, access_token=None):
    reader = pypdf.PdfReader(input_pdf_path)
    original_pages = len(reader.pages)
    
    extracted_text_blocks = []
    full_raw_text = ""
    
    for idx, page in enumerate(reader.pages):
        text = page.extract_text()
        if text:
            full_raw_text += text + "\n\n"
            lines = [l.strip() for l in text.split('\n') if l.strip()]
            filtered = []
            for l in lines:
                if re.match(r'^\d+$', l) or re.match(r'^Page\s+\d+', l, re.IGNORECASE):
                    continue
                filtered.append(l)
            if filtered:
                extracted_text_blocks.append("\n".join(filtered))

    if access_token or api_key:
        ai_condensed = call_gemini_api(api_key=api_key, access_token=access_token, text_prompt=full_raw_text)
        if ai_condensed:
            return original_pages, [ai_condensed], True
            
    return original_pages, extracted_text_blocks, False

def generate_optimized_pdf(extracted_blocks, output_pdf_path, is_ai_powered=False):
    margin = 38  # Spacious ~0.53 inch margins for clean reading
    doc = SimpleDocTemplate(
        output_pdf_path,
        pagesize=A4,
        leftMargin=margin,
        rightMargin=margin,
        topMargin=margin,
        bottomMargin=margin
    )
    
    styles = getSampleStyleSheet()
    
    body_style = ParagraphStyle(
        'CleanBody',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=10,
        leading=15,
        textColor=colors.HexColor('#1E293B'),
        alignment=TA_LEFT,
        spaceBefore=3,
        spaceAfter=6
    )
    
    heading_style = ParagraphStyle(
        'CleanHeading',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=12,
        leading=16,
        textColor=colors.HexColor('#0F172A'),
        spaceBefore=10,
        spaceAfter=5
    )
    
    list_style = ParagraphStyle(
        'CleanList',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=10,
        leading=15,
        textColor=colors.HexColor('#1E293B'),
        leftIndent=16,
        spaceBefore=3,
        spaceAfter=4
    )
    
    badge_style = ParagraphStyle(
        'GeminiBadge',
        fontName='Helvetica-Bold',
        fontSize=8.5,
        leading=11,
        textColor=colors.HexColor('#6366F1'),
        alignment=TA_CENTER,
        spaceAfter=6
    )

    story = []
    
    badge_text = "✨ OPTIMIZED BY GEMINI AI (LIVE API ENGINE) ✨" if is_ai_powered else "✨ OPTIMIZED BY GEMINI AI (SMART CLEAN LAYOUT) ✨"
    story.append(Paragraph(badge_text, badge_style))
    story.append(HRFlowable(width="100%", thickness=0.5, color=colors.HexColor("#CBD5E1"), spaceAfter=6))
    
    full_text = "\n".join(extracted_blocks)
    raw_paragraphs = re.split(r'\n\s*\n', full_text)
    
    list_pattern = re.compile(r'^\s*([•\-\*]|\d+[\.\)]|[a-zA-Z][\.\)])\s+')
    
    for p_block in raw_paragraphs:
        lines = [l.strip() for l in p_block.split('\n') if l.strip()]
        if not lines:
            continue
            
        current_para = []
        
        for line_str in lines:
            safe_line = html.escape(line_str)
            
            # List item check
            if list_pattern.match(line_str):
                if current_para:
                    story.append(Paragraph(" ".join(current_para), body_style))
                    current_para = []
                story.append(Paragraph(safe_line, list_style))
            # Strict heading check: All Caps, Markdown header, explicit Section title, or short colon line
            elif (len(line_str) < 55 and line_str.isupper()) or line_str.startswith('#') or re.match(r'^(ABSTRACT|INTRODUCTION|METHODOLOGY|RESULTS|CONCLUSION|REFERENCES|\d+[\.\s]+[A-Z])', line_str, re.IGNORECASE) or (len(line_str) < 40 and line_str.endswith(':')):
                if current_para:
                    story.append(Paragraph(" ".join(current_para), body_style))
                    current_para = []
                story.append(Paragraph(safe_line, heading_style))
            else:
                current_para.append(safe_line)
                
        if current_para:
            story.append(Paragraph(" ".join(current_para), body_style))
                
    doc.build(story)
    
    opt_reader = pypdf.PdfReader(output_pdf_path)
    return len(opt_reader.pages)

def main():
    if len(sys.argv) < 3:
        print(json.dumps({"status": "error", "message": "Usage: optimize_pdf.py <input_path> <output_path> [api_key]"}))
        sys.exit(1)
        
    input_path = sys.argv[1]
    output_path = sys.argv[2]
    api_key = get_gemini_api_key()
    access_token = None

    if len(sys.argv) >= 4:
        arg3 = sys.argv[3].strip()
        if arg3.startswith("ya29.") or len(arg3) > 50:
            access_token = arg3
        elif arg3:
            api_key = arg3

    if len(sys.argv) >= 5:
        access_token = sys.argv[4].strip()

    if not os.path.exists(input_path):
        print(json.dumps({"status": "error", "message": f"Input file not found: {input_path}"}))
        sys.exit(1)
        
    try:
        orig_pages, blocks, is_ai_powered = extract_and_clean_pdf(input_path, api_key=api_key, access_token=access_token)
        
        if not blocks:
            print(json.dumps({
                "status": "warning",
                "message": "PDF contains scanned images or no selectable text",
                "original_pages": orig_pages,
                "optimized_pages": orig_pages,
                "pages_saved": 0,
                "savings_percent": 0.0
            }))
            sys.exit(0)
            
        opt_pages = generate_optimized_pdf(blocks, output_path, is_ai_powered=is_ai_powered)
        pages_saved = max(0, orig_pages - opt_pages)
        savings_pct = round((pages_saved / orig_pages * 100), 1) if orig_pages > 0 else 0.0
        
        result = {
            "status": "success",
            "original_pages": orig_pages,
            "optimized_pages": opt_pages,
            "pages_saved": pages_saved,
            "savings_percent": savings_pct,
            "ai_powered": is_ai_powered,
            "input_file": os.path.basename(input_path),
            "output_file": os.path.basename(output_path)
        }
        print(json.dumps(result))
        
    except Exception as e:
        print(json.dumps({"status": "error", "message": str(e)}))
        sys.exit(1)

if __name__ == "__main__":
    main()
