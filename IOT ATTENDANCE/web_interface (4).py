from flask import Flask, request, render_template
from openpyxl import load_workbook, Workbook
from datetime import datetime
import mimetypes, os, traceback

mimetypes.add_type('application/wasm', '.wasm')

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, "templates"),
    static_folder=os.path.join(BASE_DIR, "static"),
)
EXCEL_FILE = os.path.join(BASE_DIR, "attendance.xlsx")

# ─── Helper ───────────────────────────────────────────────────
def get_workbook():
    print(f"🔧 Loading workbook from: {EXCEL_FILE}")
    if os.path.exists(EXCEL_FILE):
        wb = load_workbook(EXCEL_FILE)
        ws = wb.active
    else:
        wb = Workbook()
        ws = wb.active
        ws.append(["Name", "Email", "Time", "Attendance"])
        wb.save(EXCEL_FILE)
    return wb, ws

# ─── Routes ───────────────────────────────────────────────────
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/submit", methods=["POST"])
def submit():
    try:
        name  = request.form.get("name",  "").strip()
        email = request.form.get("email", "").strip().lower()

        if not name or not email:
            return render_template("index.html", error="Please fill in all fields.")

        wb, ws = get_workbook()
        print(f"  📄 Workbook rows: {ws.max_row}, cols: {ws.max_column}")

        # ── Read headers exactly as they are in Excel ──────────
        # Find each column by case-insensitive search
        header_cells = list(ws.iter_rows(min_row=1, max_row=1))[0]

        email_col  = None
        attend_col = None
        time_col   = None
        name_col   = None

        for cell in header_cells:
            val = str(cell.value).strip().lower() if cell.value else ""
            if val == "email":
                email_col = cell.column
            elif val == "attendance":
                attend_col = cell.column
            elif val == "time":
                time_col = cell.column
            elif val == "name":
                name_col = cell.column

        # Debug print — check terminal
        print(f"\n📌 Columns found → Name:{name_col} Email:{email_col} Time:{time_col} Attendance:{attend_col}")
        print(f"📩 Received → name='{name}' email='{email}'")

        if not email_col or not attend_col:
            return render_template("error.html",
                error="Excel is missing 'Email' or 'Attendance' column. Check your headers."), 500

        now_str     = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        now_display = datetime.now().strftime("%d %b %Y, %I:%M %p")

        # ── Scan every row for matching email ──────────────────
        found = False

        for row in ws.iter_rows(min_row=2):
            cell_val = row[email_col - 1].value          # email_col is 1-based
            row_email = str(cell_val).strip().lower() if cell_val else ""

            print(f"  Checking row {row[0].row}: '{row_email}' == '{email}' → {row_email == email}")

            if row_email == email:
                found = True
                row_num = row[0].row

                # Already marked?
                current = ws.cell(row=row_num, column=attend_col).value
                if current == 1:
                    print(f"  ⚠️  Already marked present")
                    return render_template("duplicate.html", name=name)

                # ✅ Mark attendance = 1
                ws.cell(row=row_num, column=attend_col).value = 1
                if time_col:
                    ws.cell(row=row_num, column=time_col).value = now_str
                if name_col:
                    ws.cell(row=row_num, column=name_col).value = name

                print(f"  ✅ Marked attendance=1 at row {row_num}")
                break

        if not found:
            print(f"  ❌ Email not found in Excel")
            return render_template("error.html",
                error=f"Email '{email}' was not found in the attendance list. Ask your teacher to add you."), 400

        wb.save(EXCEL_FILE)
        print(f"  💾 Saved Excel\n")

        return render_template("success.html", name=name, now=now_display)

    except Exception:
        traceback.print_exc()
        return render_template("error.html", error=traceback.format_exc()), 500

# ─── Run ──────────────────────────────────────────────────────
if __name__ == "__main__":
    print("\n✅ Server starting at https://192.168.4.2:5000\n")
    app.run(host="0.0.0.0", port=5000, ssl_context="adhoc", debug=True)
