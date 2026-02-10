from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from datetime import datetime
import sys
import os

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS  # PyInstaller temp folder
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

INVOICE_DIR = "bills"
os.makedirs(INVOICE_DIR, exist_ok=True)

def generate_pdf(member, amount):
    invoice_no = f"INV-{member.id}-{datetime.now().strftime('%Y%m%d%H%M')}"
    bill_date = datetime.now().strftime("%d-%m-%Y")

    file_path = f"{INVOICE_DIR}/{invoice_no}.pdf"
    c = canvas.Canvas(file_path, pagesize=A4)

    # ===== COLORS =====
    primary = HexColor("#1abc9c")
    dark = HexColor("#2c3e50")

    # ===== LOGO =====
    logo_path = resource_path("images/logo.png")

    if os.path.exists(logo_path):
        c.drawImage(
            logo_path,
            40, 770,
            width=70,
            height=70,
            mask='auto',
            preserveAspectRatio=True
        )

    # ===== HEADER =====
    c.setFont("Helvetica-Bold", 22)
    c.setFillColor(dark)
    c.drawString(150, 810, "GYM INVOICE")

    c.setFont("Helvetica", 11)
    c.drawString(150, 790, f"Invoice No : {invoice_no}")
    c.drawString(150, 770, f"Bill Date  : {bill_date}")

    # ===== LINE =====
    c.setStrokeColor(primary)
    c.setLineWidth(2)
    c.line(40, 750, 550, 750)

    # ===== MEMBER DETAILS =====
    c.setFont("Helvetica-Bold", 13)
    c.setFillColor(dark)
    c.drawString(40, 720, "Member Details")

    c.setFont("Helvetica", 12)
    c.drawString(60, 690, f"Name      : {member.name}")
    c.drawString(60, 665, f"Plan      : {member.plan}")
    c.drawString(60, 640, f"Join Date : {member.join_date}")
    c.drawString(60, 615, f"End Date  : {member.end_date}")

    # ===== PAYMENT BOX =====
    c.setStrokeColor(primary)
    c.rect(40, 540, 510, 60)

    c.setFont("Helvetica-Bold", 14)
    c.drawString(60, 575, "Total Amount")

    c.setFont("Helvetica-Bold", 18)
    c.setFillColor(primary)
    c.drawString(400, 565, f"₹ {amount}")

    # ===== FOOTER =====
    c.setFont("Helvetica-Oblique", 11)
    c.setFillColor(dark)
    c.drawString(40, 500, "Thank you for training with us 💪")
    c.drawString(40, 480, "This is a system generated invoice.")

    c.save()
    return os.path.abspath(file_path)

