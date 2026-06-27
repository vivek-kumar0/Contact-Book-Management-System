import tkinter as tk
from tkinter import ttk

# -------- PLACEHOLDER FUNCTION --------
def add_placeholder(entry, text):
    entry.insert(0, text)
    entry.config(fg="gray")

    def on_focus_in(e):
        if entry.get() == text:
            entry.delete(0, tk.END)
            entry.config(fg="white")

    def on_focus_out(e):
        if entry.get() == "":
            entry.insert(0, text)
            entry.config(fg="gray")

    entry.bind("<FocusIn>", on_focus_in)
    entry.bind("<FocusOut>", on_focus_out)


# ================= MAIN UI =================
def create_ui(root):
    root.title("📞 Contact Manager")
    root.geometry("950x700")
    root.configure(bg="#0f172a")

    # ================= HEADER =================
    header = tk.Label(
        root,
        text="📞 Contact Manager",
        font=("Segoe UI", 24, "bold"),
        fg="#38bdf8",
        bg="#0f172a"
    )
    header.pack(pady=15)

    # ================= TOP FRAME =================
    top_frame = tk.Frame(root, bg="#1e293b")
    top_frame.pack(fill="x", padx=20, pady=10)

    def styled_entry(parent, width):
        return tk.Entry(
            parent,
            width=width,
            font=("Segoe UI", 11),
            bg="#334155",
            fg="white",
            insertbackground="white",
            relief="flat"
        )

    # ================= INPUT FIELDS =================
    entry_name = styled_entry(top_frame, 18)
    entry_name.grid(row=0, column=0, padx=10, pady=12)
    add_placeholder(entry_name, "Enter Name")

    entry_phone = styled_entry(top_frame, 15)
    entry_phone.grid(row=0, column=1, padx=10)
    add_placeholder(entry_phone, "Enter Phone")

    entry_category = ttk.Combobox(
        top_frame,
        values=["Family", "Friend", "Work", "Other"],
        width=14,
        state="readonly"
    )
    entry_category.set("Select Category")
    entry_category.grid(row=0, column=2, padx=10)

    # ================= BUTTON STYLE =================
    def styled_btn(text, color):
        return tk.Button(
            top_frame,
            text=text,
            bg=color,
            fg="white",
            font=("Segoe UI", 10, "bold"),
            bd=0,
            padx=10,
            pady=5,
            activebackground=color,
            cursor="hand2"
        )

    # ================= BUTTONS =================
    btn_add = styled_btn("➕ Add", "#22c55e")
    btn_add.grid(row=0, column=3, padx=5)

    btn_update = styled_btn("✏ Update", "#3b82f6")
    btn_update.grid(row=0, column=4, padx=5)

    btn_delete = styled_btn("🗑 Delete", "#ef4444")
    btn_delete.grid(row=0, column=5, padx=5)

    btn_clear = styled_btn("🧹 Clear", "#f59e0b")
    btn_clear.grid(row=1, column=3, padx=5, pady=5)

    btn_reset = styled_btn("🔄 Reset", "#8b5cf6")
    btn_reset.grid(row=1, column=4, padx=5)

    btn_image = styled_btn("🖼 Image", "#06b6d4")
    btn_image.grid(row=1, column=5, padx=5)

    btn_export = styled_btn("⬇ Export", "#6366f1")
    btn_export.grid(row=0, column=6, padx=5)

    btn_import = styled_btn("⬆ Import", "#f97316")
    btn_import.grid(row=1, column=6, padx=5)

    # ================= SEARCH (ENHANCED UX) =================
    search_var = tk.StringVar()

    search_entry = tk.Entry(
        root,
        textvariable=search_var,
        font=("Segoe UI", 12),
        width=45,
        bg="#1e293b",
        fg="white",
        insertbackground="white",
        relief="flat",
        highlightthickness=2,
        highlightbackground="#334155",
        highlightcolor="#facc15"   # 🔥 yellow focus highlight
    )
    search_entry.pack(pady=12)
    add_placeholder(search_entry, "🔍 Search contacts...")

    # ================= FILTER =================
    filter_var = tk.StringVar(value="All")

    filter_frame = tk.Frame(root, bg="#0f172a")
    filter_frame.pack()

    filter_menu = tk.OptionMenu(filter_frame, filter_var, "All", "Favorites", "Recent")
    filter_menu.config(
        bg="#1e293b",
        fg="white",
        width=12,
        activebackground="#334155",
        relief="flat"
    )
    filter_menu.pack()

    # ================= IMAGE PREVIEW =================
    img_label = tk.Label(root, bg="#0f172a")
    img_label.pack(pady=5)

    # ================= STATS =================
    stats_label = tk.Label(
        root,
        text="Total: 0 | Favorites: 0",
        font=("Segoe UI", 10),
        fg="#94a3b8",
        bg="#0f172a"
    )
    stats_label.pack(pady=5)

    # ================= CONTACT LIST =================
    canvas = tk.Canvas(root, bg="#0f172a", highlightthickness=0)
    scrollbar = tk.Scrollbar(root, orient="vertical", command=canvas.yview)

    card_container = tk.Frame(canvas, bg="#0f172a")

    def on_configure(event):
        canvas.configure(scrollregion=canvas.bbox("all"))

    card_container.bind("<Configure>", on_configure)

    canvas.create_window((0, 0), window=card_container, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.pack(side="left", fill="both", expand=True, padx=10)
    scrollbar.pack(side="right", fill="y")

    # ================= RETURN =================
    return {
        "entry_name": entry_name,
        "entry_phone": entry_phone,
        "entry_category": entry_category,
        "search_var": search_var,
        "filter_var": filter_var,
        "card_container": card_container,
        "img_label": img_label,
        "stats_label": stats_label,

        "btn_add": btn_add,
        "btn_update": btn_update,
        "btn_delete": btn_delete,
        "btn_clear": btn_clear,
        "btn_reset": btn_reset,
        "btn_image": btn_image,
        "btn_export": btn_export,
        "btn_import": btn_import
    }