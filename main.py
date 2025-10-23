# 📇 Contact Management System
# Week 3 Project - Functions and Dictionaries

# Dictionary to store contacts (name → phone)
contacts = {}

# Function to add a contact
def add_contact(name, phone):
    if name in contacts:
        print(f"⚠️ {name} already exists in contacts!")
    else:
        contacts[name] = phone
        print(f"✅ Contact '{name}' added successfully!")

# Function to search for a contact
def search_contact(name):
    if name in contacts:
        print(f"📞 {name}: {contacts[name]}")
    else:
        print(f"❌ Contact '{name}' not found.")

# Function to display all contacts
def display_contacts():
    if not contacts:
        print("📭 No contacts found.")
    else:
        print("\n===== CONTACT LIST =====")
        for name, phone in contacts.items():
            print(f"{name:<15} : {phone}")
        print("=========================\n")

# Function to delete a contact
def delete_contact(name):
    if name in contacts:
        del contacts[name]
        print(f"🗑️ Contact '{name}' deleted successfully.")
    else:
        print(f"❌ Contact '{name}' not found.")

# Function to update a contact
def update_contact(name, new_phone):
    if name in contacts:
        contacts[name] = new_phone
        print(f"🔁 Contact '{name}' updated successfully!")
    else:
        print(f"❌ Contact '{name}' not found.")

# Function to show menu
def show_menu():
    print("""
===== CONTACT MANAGEMENT MENU =====
1. Add Contact
2. Search Contact
3. Display All Contacts
4. Update Contact
5. Delete Contact
6. Exit
====================================
""")

# 🎯 Main Program Loop
while True:
    show_menu()
    choice = input("Enter your choice (1-6): ")

    if choice == "1":
        name = input("Enter contact name: ")
        phone = input("Enter phone number: ")
        add_contact(name, phone)

    elif choice == "2":
        name = input("Enter name to search: ")
        search_contact(name)

    elif choice == "3":
        display_contacts()

    elif choice == "4":
        name = input("Enter name to update: ")
        new_phone = input("Enter new phone number: ")
        update_contact(name, new_phone)

    elif choice == "5":
        name = input("Enter name to delete: ")
        delete_contact(name)

    elif choice == "6":
        print("👋 Exiting Contact Management System. Goodbye!")
        break

    else:
        print("❌ Invalid choice. Please enter a number between 1 and 6.")
