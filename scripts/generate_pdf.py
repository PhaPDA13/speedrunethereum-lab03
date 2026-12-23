import json
import os
from datetime import datetime
from fpdf import FPDF
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(ROOT, "scripts", "submission_data.json")
OUT_PDF = os.path.join(ROOT, "23120315.pdf")

FONT_REGULAR = r"C:\Windows\Fonts\arial.ttf"
FONT_BOLD = r"C:\Windows\Fonts\arialbd.ttf"


class ReportPDF(FPDF):
    def header(self):
        if self.page_no() == 1:
            return
        self.set_font("ArialVN", size=8)
        self.set_text_color(110, 110, 110)
        self.cell(0, 8, "SpeedRunEthereum - LAB 03 | MSSV: 23120315", align="R", new_x="LMARGIN", new_y="NEXT")
        self.set_draw_color(220, 220, 220)
        self.line(15, 16, 195, 16)
        self.ln(2)

    def footer(self):
        self.set_y(-12)
        self.set_font("ArialVN", size=8)
        self.set_text_color(120, 120, 120)
        self.cell(0, 8, f"Trang {self.page_no()}/{{nb}}", align="C")


def main():
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    mssv = data["mssv"]
    out_path = os.path.join(ROOT, f"{mssv}.pdf")

    pdf = ReportPDF(orientation="P", unit="mm", format="A4")
    pdf.set_margins(15, 15, 15)
    pdf.set_auto_page_break(auto=True, margin=16)
    pdf.alias_nb_pages()

    pdf.add_font("ArialVN", "", FONT_REGULAR)
    pdf.add_font("ArialVN", "B", FONT_BOLD)

    # Cover / Summary Page
    pdf.add_page()
    pdf.set_fill_color(24, 43, 86)
    pdf.rect(0, 0, 210, 46, "F")

    pdf.set_y(12)
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("ArialVN", "B", 20)
    pdf.cell(0, 10, "BÁO CÁO NỘP BÀI LAB 03", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("ArialVN", "", 13)
    pdf.cell(0, 8, "SpeedRunEthereum - Phần Cá Nhân (Challenge #0 đến #5)", align="C", new_x="LMARGIN", new_y="NEXT")

    pdf.set_y(54)
    pdf.set_text_color(30, 30, 30)
    pdf.set_font("ArialVN", "B", 12)
    pdf.cell(0, 8, "1. Thông tin sinh viên & Repository", new_x="LMARGIN", new_y="NEXT")
    pdf.set_draw_color(24, 43, 86)
    pdf.line(15, pdf.get_y(), 195, pdf.get_y())
    pdf.ln(3)

    info_rows = [
        ("MSSV", mssv),
        ("Môn học / Bài tập", data.get("course", "Blockchain - LAB 03")),
        ("Họ tên", data.get("student_name") or "(Điền họ tên)"),
        ("GitHub Repository", data.get("github_repo", "")),
        ("Địa chỉ ví SpeedRunEthereum", data.get("wallet_address") or "(Điền địa chỉ ví sau khi submit)"),
        ("Ngày xuất báo cáo", datetime.now().strftime("%Y-%m-%d %H:%M")),
    ]
    for label, val in info_rows:
        pdf.set_font("ArialVN", "B", 10)
        pdf.cell(55, 7, f"{label}:", new_x="RIGHT", new_y="TOP")
        pdf.set_font("ArialVN", "", 10)
        if str(val).startswith("http") and "<" not in str(val):
            pdf.set_text_color(17, 85, 204)
            pdf.multi_cell(125, 7, str(val), link=str(val))
            pdf.set_text_color(30, 30, 30)
        else:
            pdf.multi_cell(125, 7, str(val))

    pdf.ln(5)
    pdf.set_font("ArialVN", "B", 12)
    pdf.cell(0, 8, "2. Tổng hợp Challenge #0 – #5", new_x="LMARGIN", new_y="NEXT")
    pdf.line(15, pdf.get_y(), 195, pdf.get_y())
    pdf.ln(3)

    # Summary table
    col_w = [10, 34, 40, 56, 40]
    headers = ["#", "Challenge", "Test Local", "Contract (Sepolia)", "Vercel URL"]
    pdf.set_fill_color(235, 240, 248)
    pdf.set_font("ArialVN", "B", 9)
    for w, h in zip(col_w, headers):
        pdf.cell(w, 8, h, border=1, fill=True, align="C")
    pdf.ln()

    pdf.set_font("ArialVN", "", 8)
    for ch in data["challenges"]:
        pdf.cell(col_w[0], 8, str(ch["id"]), border=1, align="C")
        pdf.cell(col_w[1], 8, ch["name"], border=1)
        pdf.cell(col_w[2], 8, ch.get("local_test_status", "Pending"), border=1, align="C")
        addr = ch.get("contract_address", "TBD")
        if len(addr) > 22:
            addr = addr[:10] + "..." + addr[-8:]
        pdf.cell(col_w[3], 8, addr, border=1, align="C")
        vurl = ch.get("vercel_url", "TBD")
        if len(vurl) > 26:
            vurl = vurl.replace("https://", "")[:24] + "..."
        pdf.cell(col_w[4], 8, vurl, border=1, align="C")
        pdf.ln()

    pdf.ln(6)
    pdf.set_font("ArialVN", "", 9)
    pdf.set_text_color(90, 90, 90)
    pdf.multi_cell(
        0,
        5,
        "Ghi chú: File này được tạo tự động từ scripts/submission_data.json và thư mục screenshots/. "
        "Sau khi deploy lên Sepolia/Vercel và chụp screenshot minh chứng submission trên speedrunethereum.com, "
        "chạy lại `python scripts/generate_pdf.py` để cập nhật bản nộp cuối cùng.",
    )
    pdf.set_text_color(30, 30, 30)

    # Challenge detail pages
    for ch in data["challenges"]:
        pdf.add_page()
        pdf.set_font("ArialVN", "B", 14)
        pdf.set_text_color(24, 43, 86)
        pdf.cell(0, 9, f"Challenge #{ch['id']}: {ch['name']}", new_x="LMARGIN", new_y="NEXT")
        pdf.set_draw_color(24, 43, 86)
        pdf.line(15, pdf.get_y(), 195, pdf.get_y())
        pdf.ln(3)

        pdf.set_text_color(30, 30, 30)
        details = [
            ("Thư mục mã nguồn", ch["folder"]),
            ("Trang SpeedRunEthereum", ch["url"]),
            ("Trạng thái test local", ch.get("local_test_status", "Pending")),
            ("Sepolia Contract Address", ch.get("contract_address", "TBD")),
            ("Live Vercel URL", ch.get("vercel_url", "TBD")),
        ]
        for label, val in details:
            pdf.set_font("ArialVN", "B", 10)
            pdf.cell(52, 6.5, f"{label}:", new_x="RIGHT", new_y="TOP")
            pdf.set_font("ArialVN", "", 10)
            if str(val).startswith("http"):
                pdf.set_text_color(17, 85, 204)
                pdf.multi_cell(128, 6.5, str(val), link=str(val))
                pdf.set_text_color(30, 30, 30)
            else:
                pdf.multi_cell(128, 6.5, str(val))

        pdf.ln(4)
        pdf.set_font("ArialVN", "B", 11)
        pdf.cell(0, 7, "Screenshot minh chứng submission:", new_x="LMARGIN", new_y="NEXT")
        pdf.ln(2)

        img_path = os.path.join(ROOT, ch["screenshot"])
        if os.path.exists(img_path):
            with Image.open(img_path) as im:
                iw, ih = im.size
            max_w, max_h = 180.0, 175.0
            ratio = min(max_w / iw, max_h / ih)
            draw_w, draw_h = iw * ratio, ih * ratio
            pdf.image(img_path, x=15 + (max_w - draw_w) / 2, w=draw_w, h=draw_h)
        else:
            y0 = pdf.get_y()
            pdf.set_draw_color(180, 180, 180)
            pdf.set_fill_color(248, 249, 251)
            pdf.rect(15, y0, 180, 95, "DF")
            pdf.set_y(y0 + 38)
            pdf.set_font("ArialVN", "B", 11)
            pdf.set_text_color(140, 140, 140)
            pdf.cell(0, 8, "CHƯA CÓ SCREENSHOT MINH CHỨNG", align="C", new_x="LMARGIN", new_y="NEXT")
            pdf.set_font("ArialVN", "", 9)
            pdf.cell(0, 6, f"Lưu ảnh tại: {ch['screenshot']} rồi chạy lại generate_pdf.py", align="C")
            pdf.set_text_color(30, 30, 30)

    # Optional profile overview screenshot
    profile_path = os.path.join(ROOT, "screenshots", "profile_overview.png")
    if os.path.exists(profile_path):
        pdf.add_page()
        pdf.set_font("ArialVN", "B", 14)
        pdf.set_text_color(24, 43, 86)
        pdf.cell(0, 9, "Tổng quan Profile SpeedRunEthereum", new_x="LMARGIN", new_y="NEXT")
        pdf.line(15, pdf.get_y(), 195, pdf.get_y())
        pdf.ln(5)
        with Image.open(profile_path) as im:
            iw, ih = im.size
        max_w, max_h = 180.0, 220.0
        ratio = min(max_w / iw, max_h / ih)
        draw_w, draw_h = iw * ratio, ih * ratio
        pdf.image(profile_path, x=15 + (max_w - draw_w) / 2, w=draw_w, h=draw_h)

    pdf.output(out_path)
    print(f"Generated: {out_path}")


if __name__ == "__main__":
    main()
