from storage import load_contacts, save_contacts
import datetime

# ================= ADD CONTACT =================
def add_contact(name, phone, image="", category="General"):
    contacts = load_contacts()

    contacts.append({
        "name": name,
        "phone": phone,
        "image": image if image else "",
        "favorite": False,
        "category": category,   # ✅ FIXED
        "created_at": str(datetime.date.today())
    })

    save_contacts(contacts)


# ================= DELETE CONTACT =================
def delete_contact(index):
    contacts = load_contacts()

    if 0 <= index < len(contacts):
        contacts.pop(index)
        save_contacts(contacts)


# ================= UPDATE CONTACT =================
def update_contact(index, name, phone, image="", category="General"):
    contacts = load_contacts()

    if 0 <= index < len(contacts):
        old = contacts[index]

        contacts[index] = {
            "name": name,
            "phone": phone,
            "image": image if image else old.get("image", ""),
            "favorite": old.get("favorite", False),
            "category": category,   # ✅ FIXED
            "created_at": old.get("created_at", str(datetime.date.today()))
        }

        save_contacts(contacts)


# ================= GET CONTACTS =================
def get_contacts():
    contacts = load_contacts()

    for c in contacts:
        c.setdefault("name", "")
        c.setdefault("phone", "")
        c.setdefault("image", "")
        c.setdefault("favorite", False)
        c.setdefault("category", "General")
        c.setdefault("created_at", str(datetime.date.today()))

    return contacts