import tkinter as tk
from tkinter import messagebox
from classPhoneBook import PhoneBook

def run_gui(collection):
    book = tk.Tk()
    book.title("Phone Book")
    book.geometry('400x500')

    tk.Label(book, text="Ім'я").pack(pady=5)
    entry_name = tk.Entry(book, width=40)
    entry_name.pack()

    tk.Label(book, text="Телефон").pack(pady=5)
    entry_phone = tk.Entry(book, width=40)
    entry_phone.pack()

    tk.Label(book, text="Додатковий телефон (якщо є)").pack(pady=5)
    entry_homePhone = tk.Entry(book, width=40)
    entry_homePhone.pack()

    tk.Label(book, text="Домашня адреса").pack(pady=5)
    entry_address = tk.Entry(book, width=40)
    entry_address.pack()

#function button
    def save():
        name = entry_name.get()
        phone = entry_phone.get()
        homePhone = entry_homePhone.get()
        address = entry_address.get()

        pb = PhoneBook(name, phone, homePhone, address)
        collection.insert_one(pb.to_dict())
        messagebox.showinfo("Збережено", f"Дані {pb.name} додані у базу!")

    def delete():
        name = entry_name.get()
        result = collection.delete_one({"name": name})
        if result.deleted_count > 0:
            messagebox.showinfo("Видалено", f"Користувач {name} видалений")
        else:
            messagebox.showwarning("Помилка", f"Користувача {name} не знайдено")

    def find():
        name = entry_name.get()
        user = collection.find_one({"name": name})
        if user:
            messagebox.showinfo("Знайдено", f"{user}")
        else:
            messagebox.showwarning("Не знайдено", f"Користувача {name} немає")

    def edit():
        name = entry_name.get()
        new_data = {
            "phone": entry_phone.get(),
            "homePhone": entry_homePhone.get(),
            "address": entry_address.get()
        }
        result = collection.update_one({"name": name}, {"$set": new_data})
        if result.modified_count > 0:
            messagebox.showinfo("Оновлено", f"Дані {name} змінені")
        else:
            messagebox.showwarning("Помилка", f"Користувача {name} не знайдено")
#   button

    tk.Button(book, text="Зберегти", command=save, width=20, bg="lightgreen").pack(pady=10)
    tk.Button(book, text="Видалити", command=delete, width=20, bg="lightcoral").pack(pady=5)
    tk.Button(book, text="Знайти", command=find, width=20, bg="lightblue").pack(pady=5)
    tk.Button(book, text="Редагувати", command=edit, width=20, bg="khaki").pack(pady=5)

    book.mainloop()