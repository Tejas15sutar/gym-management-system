import tkinter as tk
from tkinter import ttk
from collections import defaultdict

from PIL import Image, ImageTk
from datetime import date
from tkinter import messagebox

from bill_pdf import generate_pdf
from database import setup, connect
from models import Member

import os
import sys
import os

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS  # PyInstaller temp folder
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)





setup()

# ================= ROOT =================
root = tk.Tk()
root.title("Gym Management System")
root.geometry("900x600")

# ================= BACKGROUND =================
bg_img = Image.open(resource_path("images/background.png"))
bg_label = tk.Label(root)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)

bg_photo = None

def resize_bg(event):
    global bg_photo
    if event.width < 2 or event.height < 2:
        return
    resized = bg_img.resize((event.width, event.height), Image.LANCZOS)
    bg_photo = ImageTk.PhotoImage(resized)
    bg_label.config(image=bg_photo)

root.bind("<Configure>", resize_bg)
bg_label.lower()

# ================= LOGO =================
logo_img = Image.open(resource_path("images/logo.png"))
logo_photo = ImageTk.PhotoImage(logo_img)
logo_label = tk.Label(root, image=logo_photo, bg="white")
logo_label.image = logo_photo
logo_label.pack(pady=15)

# ================= UTIL =================
def clear():
    for w in root.winfo_children():
        if w not in [bg_label, logo_label]:
            w.destroy()

# ================= LOGIN =================
def login():
    if user.get() == "admin" and pwd.get() == "1234":
        dashboard()
    else:
        messagebox.showerror("Error", "Invalid Credentials")

# ================= DASHBOARD =================
def add_hover_effect(widget, hover_bg, normal_bg, hover_fg="white", normal_fg="black"):
    widget.bind("<Enter>", lambda e: widget.config(bg=hover_bg, fg=hover_fg))
    widget.bind("<Leave>", lambda e: widget.config(bg=normal_bg, fg=normal_fg))

def dashboard():
    clear()

    tk.Label(
        root,
        text="ADMIN DASHBOARD",
        font=("Arial", 30, "bold"),
        fg="#ffffff",
        bg="#000000"
    ).pack(pady=(30, 10))

    tk.Label(
        root,
        text="Gym Management System",
        font=("Arial", 13),
        fg="#dddddd",
        bg="#000000"
    ).pack(pady=(0, 20))

    # ---- GLASS CARD ----
    shadow = tk.Frame(root, bg="#000000")
    shadow.place(relx=0.5, rely=0.55, anchor="center", width=520, height=380)

    card = tk.Frame(root, bg="#ffffff", bd=1, relief="solid")
    card.place(relx=0.5, rely=0.55, anchor="center", width=520, height=380)

    btn_frame = tk.Frame(card, bg="#ffffff")
    btn_frame.pack(expand=True, padx=30, pady=30)

    options = [
        ("Add Member", add_member),
        ("View Members", view_members),
        ("Add Trainer", add_trainer),
        ("View Trainers", view_trainers),
        ("Mark Attendance", mark_attendance),
        ("View Attendance", view_attendance),
        ("Generate Bill", generate_bill),
        ("Exit", root.quit)
    ]

    row = 0
    col = 0

    for text, cmd in options:
        btn = tk.Button(
            btn_frame,
            text=text,
            width=22,
            height=2,
            font=("Arial", 11, "bold"),
            bg="#f5f5f5",
            fg="#222222",
            relief="flat",
            command=cmd
        )
        btn.grid(row=row, column=col, padx=15, pady=12)

        # 👉 HOVER EFFECT (GREEN)
        add_hover_effect(
            widget=btn,
            hover_bg="#27ae60",   # green
            normal_bg="#f5f5f5"
        )

        col += 1
        if col == 2:
            col = 0
            row += 1


def get_next_member_id():
    con = connect()
    cur = con.cursor()
    cur.execute("SELECT MAX(id) FROM members")
    last_id = cur.fetchone()[0]
    con.close()

    if last_id is None:
        return 1
    else:
        return int(last_id) + 1



# ================= ADD MEMBER (UPDATED UI) =================
def add_member():
    clear()

    tk.Label(
        root,
        text="Add Member",
        font=("Arial", 24, "bold"),
        bg="#ffffff",
        fg="#222222"
    ).pack(pady=20)

    card = tk.Frame(root, bg="#ffffff", bd=2, relief="groove")
    card.pack(pady=10, padx=30)

    entries = {}

    fields = [
        ("ID", 0, 0),
        ("Phone", 0, 1),
        ("Name", 1, 0),
        ("Plan", 1, 1),
        ("Age", 2, 0),
        ("Fees", 2, 1),
        ("Join date", 3, 0),
        ("End date", 3, 1),
    ]

    for field, r, c in fields:
        tk.Label(
            card,
            text=field,
            bg="#ffffff",
            fg="#222222",
            font=("Arial", 11, "bold")
        ).grid(row=r*2, column=c, padx=25, pady=(15, 5), sticky="w")

        e = tk.Entry(
            card,
            width=28,
            font=("Arial", 11),
            relief="solid",
            bd=1
        )
        e.grid(row=r*2 + 1, column=c, padx=25, pady=(0, 10))
        entries[field] = e

    # AUTO GENERATED ID
    next_id = get_next_member_id()
    entries["ID"].insert(0, str(next_id))
    entries["ID"].config(state="disabled")

    # ----- BUTTONS OUTSIDE CARD -----
    btn_frame = tk.Frame(root)
    btn_frame.pack(pady=20)

    def save():
        con = connect()
        cur = con.cursor()

        cur.execute(
            "INSERT INTO members VALUES (?,?,?,?,?,?,?,?)",
            (
                next_id,
                entries["Name"].get(),
                int(entries["Age"].get()),
                entries["Phone"].get(),
                entries["Plan"].get(),
                int(entries["Fees"].get()),
                entries["Join date"].get(),
                entries["End date"].get()
            )
        )

        con.commit()
        con.close()
        messagebox.showinfo("Success", "Member Added Successfully")
        dashboard()

    tk.Button(
        btn_frame,
        text="Save",
        width=18,
        bg="#2ecc71",
        fg="white",
        font=("Arial", 11, "bold"),
        command=save
    ).pack(side="left", padx=10)

    tk.Button(
        btn_frame,
        text="Back",
        width=18,
        bg="#7f8c8d",
        fg="white",
        font=("Arial", 11, "bold"),
        command=dashboard
    ).pack(side="left", padx=10)

# ================= VIEW MEMBERS =================
def view_members():
    clear()

    tk.Label(
        root,
        text="Members List",
        font=("Arial", 20, "bold"),
        bg="#ffffff",
        fg="#222222"
    ).pack(pady=10)

    # ================= SEARCH BAR =================
    search_frame = tk.Frame(root, bg="#ffffff")
    search_frame.pack(pady=8)

    tk.Label(
        search_frame,
        text="Search:",
        font=("Arial", 11, "bold"),
        bg="#ffffff"
    ).pack(side="left", padx=5)

    search_entry = tk.Entry(search_frame, width=100, font=("Arial", 11))
    search_entry.pack(side="left", padx=5)

    tk.Button(
        search_frame,
        text="Search",
        font=("Arial", 10, "bold"),
        command=lambda: load_data(search_entry.get())
    ).pack(side="left", padx=8)

    tk.Button(
        search_frame,
        text="Clear",
        font=("Arial", 10),
        command=lambda: clear_search()
    ).pack(side="left", padx=5)

    # ================= TABLE =================
    container = tk.Frame(root, bg="#ffffff")
    container.pack(fill="both", expand=True, padx=20, pady=10)

    columns = ("ID", "Name", "Age", "Phone", "Plan", "Fees", "Join Date", "End Date")

    tree = ttk.Treeview(
        container,
        columns=columns,
        show="headings",
        height=12
    )

    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, anchor="center")

    tree.column("ID", width=80)
    tree.column("Name", width=160, anchor="w")
    tree.column("Age", width=60)
    tree.column("Phone", width=120)
    tree.column("Plan", width=120)
    tree.column("Fees", width=100)
    tree.column("Join Date", width=120)
    tree.column("End Date", width=120)

    tree.pack(side="left", fill="both", expand=True)

    scrollbar = ttk.Scrollbar(container, orient="vertical", command=tree.yview)
    scrollbar.pack(side="right", fill="y")
    tree.configure(yscrollcommand=scrollbar.set)

    # ================= DATA LOAD FUNCTION =================
    def load_data(query=""):
        tree.delete(*tree.get_children())

        con = connect()
        cur = con.cursor()

        if query:
            cur.execute("""
                SELECT * FROM members
                WHERE id LIKE ?
                OR name LIKE ?
                OR phone LIKE ?
                OR plan LIKE ?
            """, (
                f"%{query}%",
                f"%{query}%",
                f"%{query}%",
                f"%{query}%"
            ))
        else:
            cur.execute("SELECT * FROM members")

        rows = cur.fetchall()
        con.close()

        for row in rows:
            tree.insert("", "end", values=row)

    def clear_search():
        search_entry.delete(0, tk.END)
        load_data()

    # Load all members initially
    load_data()

    tk.Button(
        root,
        text="Back",
        width=20,
        bg="#7f8c8d",
        fg="white",
        font=("Arial", 15),
        command=dashboard
    ).pack(pady=12)

# ================= TRAINER =================
def add_trainer():
    clear()
    tk.Label(root, text="Add Trainer", font=("Arial", 20), bg="#ffffff").pack(pady=15)

    card = tk.Frame(root, bg="#ffffff", bd=2, relief="groove")
    card.pack(pady=10)

    entries = {}
    fields = ["Trainer ID", "Name", "Specialization"]

    for i, f in enumerate(fields):
        tk.Label(card, text=f, bg="#ffffff", font=("Arial", 11, "bold")).grid(row=i*2, column=0, padx=20, pady=(10, 5), sticky="w")
        e = tk.Entry(card, width=30)
        e.grid(row=i*2+1, column=0, padx=20)
        entries[f] = e

    def save():
        con = connect()
        cur = con.cursor()
        cur.execute("INSERT INTO trainers VALUES (?,?,?)",
                    (entries["Trainer ID"].get(), entries["Name"].get(), entries["Specialization"].get()))
        con.commit()
        con.close()
        messagebox.showinfo("Success", "Trainer Added")
        dashboard()

    tk.Button(card, text="Save", bg="#2ecc71", fg="white", width=15, command=save).grid(pady=15)
    tk.Button(card, text="Back", bg="#7f8c8d", fg="white", width=15, command=dashboard).grid()

def view_trainers():
    clear()

    tk.Label(
        root,
        text="Trainer List",
        font=("Arial", 20, "bold"),
        bg="#ffffff",
        fg="#222222"
    ).pack(pady=15)

    container = tk.Frame(root, bg="#ffffff")
    container.pack(fill="both", expand=True, padx=20, pady=10)

    columns = ("Trainer ID", "Name", "Specialization")

    tree = ttk.Treeview(
        container,
        columns=columns,
        show="headings",
        height=12
    )

    # Headings
    tree.heading("Trainer ID", text="Trainer ID")
    tree.heading("Name", text="Name")
    tree.heading("Specialization", text="Specialization")

    # Column widths
    tree.column("Trainer ID", width=120, anchor="center")
    tree.column("Name", width=200)
    tree.column("Specialization", width=200)

    tree.pack(side="left", fill="both", expand=True)

    # Scrollbar
    scrollbar = ttk.Scrollbar(container, orient="vertical", command=tree.yview)
    scrollbar.pack(side="right", fill="y")
    tree.configure(yscrollcommand=scrollbar.set)

    # Fetch data
    con = connect()
    cur = con.cursor()
    rows = cur.execute("SELECT * FROM trainers").fetchall()
    con.close()

    for row in rows:
        tree.insert("", "end", values=row)

    tk.Button(
        root,
        text="Back",
        width=20,
        bg="#7f8c8d",
        fg="white",
        font=("Arial", 11),
        command=dashboard
    ).pack(pady=15)


# ================= ATTENDANCE =================
def mark_attendance():
    clear()

    tk.Label(
        root,
        text="Mark Trainer Attendance",
        font=("Arial", 20, "bold"),
        bg="#ffffff"
    ).pack(pady=15)

    tk.Label(root, text="Trainer ID", bg="#ffffff").pack()
    tid = tk.Entry(root)
    tid.pack(pady=5)

    def mark():
        if not tid.get():
            messagebox.showerror("Error", "Trainer ID is required")
            return

        today = date.today().strftime("%d-%m-%Y")
        con = connect()
        cur = con.cursor()

        cur.execute(
            "INSERT INTO attendance VALUES (?, ?)",
            (tid.get(), today)
        )

        con.commit()
        con.close()

        messagebox.showinfo("Success", "Attendance Marked")
        dashboard()

    tk.Button(root, text="Mark Attendance", command=mark).pack(pady=10)
    tk.Button(root, text="Back", command=dashboard).pack()


def view_attendance():
    clear()

    tk.Label(
        root,
        text="Trainer Attendance",
        font=("Arial", 22, "bold"),
        bg="#ffffff",
        fg="#222222"
    ).pack(pady=15)

    container = tk.Frame(root, bg="#ffffff")
    container.pack(fill="both", expand=True, padx=20, pady=10)

    # ================= TRAINER LIST =================
    left_frame = tk.Frame(container, bg="#ffffff")
    left_frame.pack(side="left", fill="y", padx=(0, 15))

    tk.Label(
        left_frame,
        text="Trainers",
        font=("Arial", 14, "bold"),
        bg="#ffffff"
    ).pack(pady=5)

    style = ttk.Style()
    style.configure(
        "Trainer.Treeview",
        font=("Arial", 13)  # 👈 increase size here
    )
    style.configure(
        "Trainer.Treeview.Heading",
        font=("Arial", 14)
    )

    trainer_tree = ttk.Treeview(
        left_frame,
        columns=("Name",),
        show="headings",
        height=15,
        style="Trainer.Treeview"
    )

    trainer_tree.heading("Name", text="Trainer Name")
    trainer_tree.column("Name", width=250)

    trainer_tree.pack(fill="y")

    # ================= ATTENDANCE DETAILS =================
    right_frame = tk.Frame(container, bg="#ffffff")
    right_frame.pack(side="left", fill="both", expand=True)

    tk.Label(
        right_frame,
        text="Monthly Attendance",
        font=("Arial", 14, "bold"),
        bg="#ffffff"
    ).pack(pady=5)

    detail_tree = ttk.Treeview(
        right_frame,
        columns=("Month", "Count"),
        show="headings",
        height=15
    )
    detail_tree.heading("Month", text="Month")
    detail_tree.heading("Count", text="Days Present")

    detail_tree.column("Month", width=150, anchor="center")
    detail_tree.column("Count", width=120, anchor="center")

    detail_tree.pack(fill="both", expand=True)

    # ================= FETCH TRAINERS =================
    con = connect()
    cur = con.cursor()

    cur.execute("""
        SELECT DISTINCT t.id, t.name
        FROM trainers t
        JOIN attendance a ON t.id = a.trainer_id
    """)
    trainers = cur.fetchall()
    con.close()

    trainer_map = {}

    for tid, name in trainers:
        trainer_tree.insert("", "end", values=(name,))
        trainer_map[name] = tid

    # ================= CLICK EVENT =================
    def show_monthly_attendance(event):
        selected = trainer_tree.focus()
        if not selected:
            return

        trainer_name = trainer_tree.item(selected)["values"][0]
        trainer_id = trainer_map[trainer_name]

        detail_tree.delete(*detail_tree.get_children())

        con = connect()
        cur = con.cursor()
        cur.execute(
            "SELECT date FROM attendance WHERE trainer_id=?",
            (trainer_id,)
        )
        dates = cur.fetchall()
        con.close()

        monthly_count = defaultdict(int)

        for (d,) in dates:
            # d = DD-MM-YYYY
            month_year = d[3:]  # MM-YYYY
            monthly_count[month_year] += 1

        for month, count in sorted(monthly_count.items()):
            detail_tree.insert("", "end", values=(month, count))

    trainer_tree.bind("<<TreeviewSelect>>", show_monthly_attendance)

    tk.Button(
        root,
        text="Back",
        width=20,
        bg="#7f8c8d",
        fg="white",
        font=("Arial", 14),
        command=dashboard
    ).pack(pady=15)


# ================= BILL =================
def print_pdf(path):
    path = os.path.abspath(path)

    if not os.path.exists(path):
        messagebox.showerror(
            "Print Error",
            f"File not found:\n{path}"
        )
        return

    if os.name == "nt":  # Windows
        os.startfile(path, "print")

def generate_bill():
    clear()

    tk.Label(root, text="Generate Bill", font=("Arial", 20, "bold"), bg="#ffffff").pack(pady=15)

    tk.Label(root, text="Member ID", bg="#ffffff").pack()
    mid = tk.Entry(root, width=25)
    mid.pack(pady=5)

    def bill():
        con = connect()
        cur = con.cursor()
        m = cur.execute("SELECT * FROM members WHERE id=?", (mid.get(),)).fetchone()
        con.close()

        if not m:
            messagebox.showerror("Error", "Member Not Found")
            return

        member = Member(*m)
        pdf_path = generate_pdf(member, member.fees)

        if messagebox.askyesno("Bill Generated", "Invoice created.\nDo you want to print?"):
            print_pdf(pdf_path)

    tk.Button(root, text="Generate Invoice", width=25, command=bill).pack(pady=10)
    tk.Button(root, text="Back", command=dashboard).pack()

# ================= LOGIN UI =================
# ================= LOGIN UI =================

# ----- MAIN TITLE -----
tk.Label(
    root,
    text="GYM MANAGEMENT SYSTEM",
    font=("Arial", 26, "bold"),
    fg="#222222",
    bg="#ffffff"
).pack(pady=(40, 10))

tk.Label(
    root,
    text="Admin Login",
    font=("Arial", 14,"bold"),
    fg="#555555",
    bg="#ffffff"
).pack(pady=(0, 30))


# ----- LOGIN CARD -----
login_card = tk.Frame(
    root,
    bg="#ffffff",
    bd=2,
    relief="groove"
)
login_card.pack(padx=40, pady=10)

# Username
tk.Label(
    login_card,
    text="Username",
    font=("Arial", 11, "bold"),
    bg="#ffffff",
    fg="#222222"
).grid(row=0, column=0, sticky="w", padx=25, pady=(20, 5))

user = tk.Entry(
    login_card,
    width=32,
    font=("Arial", 11),
    relief="solid",
    bd=1
)
user.grid(row=1, column=0, padx=25, pady=(0, 15))

# Password
tk.Label(
    login_card,
    text="Password",
    font=("Arial", 11, "bold"),
    bg="#ffffff",
    fg="#222222"
).grid(row=2, column=0, sticky="w", padx=25, pady=(5, 5))

pwd = tk.Entry(
    login_card,
    width=32,
    font=("Arial", 11),
    show="*",
    relief="solid",
    bd=1
)
pwd.grid(row=3, column=0, padx=25, pady=(0, 25))


# ----- LOGIN BUTTON (PLAIN, CLEAN) -----
tk.Button(
    root,
    text="Login",
    width=20,
    height=2,
    bg="#2ecc71",
    fg="white",
    font=("Arial", 11, "bold"),
    relief="flat",
    command=login
).pack(pady=25)

# Enter key support
root.bind("<Return>", lambda e: login())

root.mainloop()
