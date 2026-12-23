import json
import os
from fpdf import FPDF
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(ROOT, "scripts", "submission_data.json")

FONT_REGULAR = r"C:\Windows\Fonts\arial.ttf"
FONT_BOLD = r"C:\Windows\Fonts\arialbd.ttf"


class ReportPDF(FPDF):
    def header(self):
        if self.page_no() == 1:
            return
        self.set_font("ArialVN", size=8)
        self.set_text_color(110, 110, 110)
        self.cell(0, 8, "Nguyễn Đăng Pha - 23120315 | Lab 03", align="R", new_x="LMARGIN", new_y="NEXT")
        self.set_draw_color(220, 220, 220)
        self.line(15, 16, 195, 16)
        self.ln(2)

    def footer(self):
        self.set_y(-12)
        self.set_font("ArialVN", size=8)
        self.set_text_color(120, 120, 120)
        self.cell(0, 8, f"{self.page_no()} / {{nb}}", align="C")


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

    # Trang 1: Thông tin và bảng tổng hợp
    pdf.add_page()
    pdf.set_text_color(25, 25, 25)
    pdf.set_font("ArialVN", "B", 18)
    pdf.cell(0, 10, "Lab 03 - SpeedRunEthereum (Phần cá nhân)", new_x="LMARGIN", new_y="NEXT")
    pdf.set_draw_color(40, 40, 40)
    pdf.line(15, pdf.get_y() + 1, 195, pdf.get_y() + 1)
    pdf.ln(6)

    info_rows = [
        ("Họ tên", data.get("student_name", "")),
        ("MSSV", mssv),
        ("Link GitHub", data.get("github_repo", "")),
    ]
    if data.get("wallet_address"):
        info_rows.append(("Ví nộp bài", data["wallet_address"]))

    for label, val in info_rows:
        pdf.set_font("ArialVN", "B", 10.5)
        pdf.cell(35, 7.5, f"{label}:", new_x="RIGHT", new_y="TOP")
        pdf.set_font("ArialVN", "", 10.5)
        if str(val).startswith("http") and "<" not in str(val):
            pdf.set_text_color(17, 85, 204)
            pdf.multi_cell(145, 7.5, str(val), link=str(val))
            pdf.set_text_color(25, 25, 25)
        else:
            pdf.multi_cell(145, 7.5, str(val))

    pdf.ln(8)
    pdf.set_font("ArialVN", "B", 12)
    pdf.cell(0, 8, "Danh sách challenge (0 - 5)", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)

    col_w = [10, 34, 34, 56, 46]
    headers = ["#", "Challenge", "Test local", "Contract (Sepolia)", "Link Vercel"]
    pdf.set_fill_color(238, 241, 245)
    pdf.set_font("ArialVN", "B", 9.5)
    for w, h in zip(col_w, headers):
        pdf.cell(w, 8.5, h, border=1, fill=True, align="C")
    pdf.ln()

    pdf.set_font("ArialVN", "", 9)
    for ch in data["challenges"]:
        pdf.cell(col_w[0], 8.5, str(ch["id"]), border=1, align="C")
        pdf.cell(col_w[1], 8.5, ch["name"], border=1)
        pdf.cell(col_w[2], 8.5, ch.get("local_test_status", "-"), border=1, align="C")
        addr = ch.get("contract_address", "TBD")
        if addr == "TBD":
            addr = "-"
        elif len(addr) > 22:
            addr = addr[:10] + "..." + addr[-8:]
        pdf.cell(col_w[3], 8.5, addr, border=1, align="C")
        vurl = ch.get("vercel_url", "TBD")
        if vurl == "TBD":
            vurl = "-"
        elif len(vurl) > 26:
            vurl = vurl.replace("https://", "")[:24] + "..."
        pdf.cell(col_w[4], 8.5, vurl, border=1, align="C")
        pdf.ln()

    pdf.ln(6)
    pdf.set_font("ArialVN", "", 9.5)
    pdf.set_text_color(70, 70, 70)
    pdf.multi_cell(0, 5.5, "Ghi chú: Cả 6 challenge đều đã code xong và pass toàn bộ test local (130/130). Ảnh chụp màn hình submit của từng bài nằm ở các trang sau.")
    pdf.set_text_color(25, 25, 25)

    # Các trang chi tiết từng challenge
    for ch in data["challenges"]:
        pdf.add_page()
        pdf.set_font("ArialVN", "B", 14)
        pdf.cell(0, 9, f"Challenge {ch['id']}: {ch['name']}", new_x="LMARGIN", new_y="NEXT")
        pdf.set_draw_color(200, 200, 200)
        pdf.line(15, pdf.get_y(), 195, pdf.get_y())
        pdf.ln(4)

        contract_val = ch.get("contract_address", "-")
        vercel_val = ch.get("vercel_url", "-")
        if contract_val == "TBD":
            contract_val = "-"
        if vercel_val == "TBD":
            vercel_val = "-"

        details = [
            ("Thư mục", ch["folder"]),
            ("Link challenge", ch["url"]),
            ("Test local", ch.get("local_test_status", "-")),
            ("Contract Sepolia", contract_val),
            ("Link Vercel", vercel_val),
        ]
        for label, val in details:
            pdf.set_font("ArialVN", "B", 10)
            pdf.cell(40, 6.5, f"{label}:", new_x="RIGHT", new_y="TOP")
            pdf.set_font("ArialVN", "", 10)
            if str(val).startswith("http"):
                pdf.set_text_color(17, 85, 204)
                pdf.multi_cell(140, 6.5, str(val), link=str(val))
                pdf.set_text_color(25, 25, 25)
            else:
                pdf.multi_cell(140, 6.5, str(val))

        pdf.ln(5)
        pdf.set_font("ArialVN", "B", 10.5)
        pdf.cell(0, 7, "Ảnh chụp minh chứng submit:", new_x="LMARGIN", new_y="NEXT")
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
            pdf.set_draw_color(190, 190, 190)
            pdf.set_fill_color(249, 249, 249)
            pdf.rect(15, y0, 180, 90, "DF")
            pdf.set_y(y0 + 38)
            pdf.set_font("ArialVN", "", 10)
            pdf.set_text_color(130, 130, 130)
            pdf.cell(0, 7, f"(Chèn ảnh {ch['screenshot']} vào đây)", align="C")
            pdf.set_text_color(25, 25, 25)

    # Ảnh tổng quan profile nếu có
    profile_path = os.path.join(ROOT, "screenshots", "profile_overview.png")
    if os.path.exists(profile_path):
        pdf.add_page()
        pdf.set_font("ArialVN", "B", 14)
        pdf.cell(0, 9, "Trang profile SpeedRunEthereum", new_x="LMARGIN", new_y="NEXT")
        pdf.set_draw_color(200, 200, 200)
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
