import tkinter as tk
from tkinter import messagebox, filedialog
from PIL import Image, ImageTk, ImageDraw
import os, shutil, datetime

from contact_manager import *
from ui import create_ui

# ---------------- INIT ----------------
root = tk.Tk()
ui = create_ui(root)

entry_name = ui["entry_name"]
entry_phone = ui["entry_phone"]
entry_category = ui["entry_category"]
search_var = ui["search_var"]
filter_var = ui["filter_var"]
card_container = ui["card_container"]
img_label = ui["img_label"]

selected_image_path = ""
selected_index = None
toast_y = 10

# ---------------- PHONE VALIDATION ----------------
def is_valid_phone(phone):
    return phone.isdigit() and len(phone) == 10

def is_duplicate(phone, current_index=None):
    contacts = get_contacts()
    for i, c in enumerate(contacts):
        if c["phone"] == phone and i != current_index:
            return True
    return False

def extract_code(category):
    if "+" in category:
        return category.split()[1]
    return ""

# ---------------- TOAST ----------------
def show_toast(msg):
    global toast_y
    toast = tk.Label(root, text=msg, bg="#333", fg="white")
    toast.place(relx=0.5, y=toast_y, anchor="center")
    toast_y += 30
    root.after(2000, lambda: toast.destroy())

# ---------------- GENDER DETECTION ----------------
def get_gender(name):
    name = (name or "").lower()

    female = ["neha", "riya", "priya", "sneha", "anita", "kavita", "simran", "preeti", "pooja", "kiran"]
    male = ["rahul", "vivek", "amit", "ravi", "ajay", "rohit", "arjun"]

    if any(name.startswith(f) for f in female):
        return "female"
    elif any(name.startswith(m) for m in male):
        return "male"
    return "male"

# ---------------- IMAGE HELPER ----------------
def make_round_image(img, size=(50, 50)):
    img = img.resize(size)

    mask = Image.new("L", size, 0)
    draw = ImageDraw.Draw(mask)
    draw.ellipse((0, 0, size[0], size[1]), fill=255)

    result = Image.new("RGBA", size)
    result.paste(img, (0, 0), mask)

    return ImageTk.PhotoImage(result)

# ---------------- IMAGE ZOOM ----------------
def zoom_image(path):
    if not path or not os.path.exists(path):
        return

    top = tk.Toplevel(root)
    top.title("Image Preview")

    img = Image.open(path)
    img = img.resize((300, 300))
    photo = ImageTk.PhotoImage(img)

    lbl = tk.Label(top, image=photo)
    lbl.image = photo
    lbl.pack()

# ---------------- DEFAULT AVATAR ----------------
def get_default_avatar(name=""):
    gender = get_gender(name)

    try:
        if gender == "female":
            img = Image.open("images/female.png")
        else:
            img = Image.open("images/male.png")
    except:
        img = Image.new("RGB", (50, 50), "#94a3b8")

    return make_round_image(img)

# ---------------- IMAGE UPLOAD ----------------
def add_image():
    global selected_image_path

    file = filedialog.askopenfilename(filetypes=[("Image", "*.jpg *.png")])
    if file:
        os.makedirs("images", exist_ok=True)
        path = os.path.join("images", os.path.basename(file))
        shutil.copy(file, path)

        selected_image_path = path

        img = Image.open(path)
        img = make_round_image(img, (60, 60))

        img_label.config(image=img)
        img_label.image = img

# ---------------- CARD (FIXED) ----------------
def create_card(contact, index, highlight=False):
    bg_color = "#475569" if highlight else "#1f1f1f"

    frame = tk.Frame(card_container, bg=bg_color, bd=1)
    frame.pack(fill="x", padx=10, pady=5)

    def select_contact(event=None):
        global selected_index, selected_image_path

        selected_index = index

        for w in card_container.winfo_children():
            w.config(bg="#1f1f1f")

        frame.config(bg="#475569")

        entry_name.delete(0, tk.END)
        entry_name.insert(0, contact["name"])

        phone = contact["phone"].split()[-1]
        entry_phone.delete(0, tk.END)
        entry_phone.insert(0, phone)

        entry_category.set(contact.get("category", "General"))
        selected_image_path = contact.get("image", "")

        show_toast("✔ Selected")

    # IMAGE
    img_path = contact.get("image", "")
    name = contact.get("name", "")

    if img_path and os.path.exists(img_path):
        img = Image.open(img_path)
        photo = make_round_image(img)
    else:
        photo = get_default_avatar(name)

    lbl_img = tk.Label(frame, image=photo, bg=bg_color, cursor="hand2")
    lbl_img.image = photo
    lbl_img.pack(side="left", padx=10)

    def image_click(event):
        select_contact()
        zoom_image(img_path)

    lbl_img.bind("<Button-1>", image_click)

    # TEXT
    text_frame = tk.Frame(frame, bg=bg_color)
    text_frame.pack(side="left", padx=5)

    name_lbl = tk.Label(text_frame, text=contact["name"],
                        fg="#38bdf8", bg=bg_color,
                        font=("Segoe UI", 13, "bold"))
    name_lbl.pack(anchor="w")

    phone_lbl = tk.Label(text_frame, text=contact["phone"],
                         fg="#e2e8f0", bg=bg_color,
                         font=("Segoe UI", 10))
    phone_lbl.pack(anchor="w")

    cat_lbl = tk.Label(text_frame, text=contact.get("category", ""),
                       fg="#facc15", bg=bg_color,
                       font=("Segoe UI", 9, "italic"))
    cat_lbl.pack(anchor="w")

    # CLICK FIX
    for widget in [frame, text_frame, name_lbl, phone_lbl, cat_lbl]:
        widget.bind("<Button-1>", select_contact)

    # BUTTONS
    tk.Button(frame, text="⭐" if contact.get("favorite") else "☆",
              command=lambda i=index: toggle_fav(i),
              bg=bg_color, fg="yellow", bd=0).pack(side="right")

    tk.Button(frame, text="🗑",
              command=lambda i=index: delete_contact_ui(i),
              bg="#ef4444", fg="white", bd=0).pack(side="right")

# ---------------- SEARCH ----------------
def search_contacts():
    keyword = search_var.get().lower()

    for w in card_container.winfo_children():
        w.destroy()

    for i, c in enumerate(get_contacts()):
        text = f"{c['name']} {c['phone']} {c.get('category','')}".lower()
        if keyword in text:
            create_card(c, i, highlight=True)

search_var.trace("w", lambda *args: search_contacts())

# ---------------- FUNCTIONS ----------------
def toggle_fav(index):
    contacts = get_contacts()
    contacts[index]["favorite"] = not contacts[index].get("favorite", False)
    save_contacts(contacts)
    refresh()

def delete_contact_ui(index):
    delete_contact(index)
    refresh()

def refresh():
    for w in card_container.winfo_children():
        w.destroy()

    for i, c in enumerate(get_contacts()):
        create_card(c, i)

    update_stats()

# ---------------- ADD ----------------
def add():
    global selected_image_path

    name = entry_name.get().strip()
    phone = entry_phone.get().strip()
    category = entry_category.get()

    if not name or not phone:
        messagebox.showerror("Error", "Fill all fields")
        return

    if not is_valid_phone(phone):
        messagebox.showerror("Error", "Phone must be 10 digits")
        return

    code = extract_code(category)
    full_phone = f"{code} {phone}" if code else phone

    if is_duplicate(full_phone):
        messagebox.showerror("Error", "Duplicate number not allowed")
        return

    contacts = get_contacts()

    contacts.append({
        "name": name,
        "phone": full_phone,
        "image": selected_image_path,
        "favorite": False,
        "category": category if category != "Select Category" else "General",
        "created_at": str(datetime.date.today())
    })

    save_contacts(contacts)
    refresh()
    show_toast("✅ Added")

# ---------------- UPDATE ----------------
def update():
    global selected_index

    if selected_index is None:
        show_toast("⚠ Select contact first")
        return

    name = entry_name.get().strip()
    phone = entry_phone.get().strip()
    category = entry_category.get()

    if not is_valid_phone(phone):
        messagebox.showerror("Error", "Phone must be 10 digits")
        return

    code = extract_code(category)
    full_phone = f"{code} {phone}" if code else phone

    if is_duplicate(full_phone, selected_index):
        messagebox.showerror("Error", "Duplicate number not allowed")
        return

    contacts = get_contacts()

    contacts[selected_index]["name"] = name
    contacts[selected_index]["phone"] = full_phone
    contacts[selected_index]["category"] = category
    contacts[selected_index]["image"] = selected_image_path

    save_contacts(contacts)
    refresh()
    show_toast("✏ Updated")

# ---------------- CLEAR ----------------
def clear():
    global selected_index, selected_image_path

    entry_name.delete(0, tk.END)
    entry_phone.delete(0, tk.END)
    entry_category.set("Select Category")
    img_label.config(image="")

    selected_index = None
    selected_image_path = ""

# ---------------- STATS ----------------
def update_stats():
    contacts = get_contacts()
    ui["stats_label"].config(
        text=f"Total: {len(contacts)} | Favorites: {sum(1 for c in contacts if c.get('favorite'))}"
    )

# ---------------- CONNECT ----------------
ui["btn_add"].config(command=add)
ui["btn_update"].config(command=update)
ui["btn_clear"].config(command=clear)
ui["btn_image"].config(command=add_image)

# ---------------- START ----------------
refresh()
root.mainloop()