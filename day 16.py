# Day 16 - Git Branching Practice
#   Contact List   
contacts = [
    {"name": "Toria Sow", "role": "Project Manager"},
    {"name": "Arnold Heather", "role": "Developer"},
    {"name": "Jessie May", "role": "Designer"}
]

#   Delete Function
def delete_contact(contact_list, name):
    for contact in contact_list:
        if name.lower() == contact ["name"].lower():
            contact_list.remove(contact)
            print(f"Contact deleted: {name}")
            return
    print(f"\n Contact not found: {name}")

#   List Function
def list_contacts(contact_list):
    print("\n" + "=" * 35)
    print ("   CONTACT BOOK")
    print("=" * 35)
    for i, contact in enumerate (contact_list):
        print(f" {i + 1} . {contact['name']} - {contact['role']}")
    print (f"Total Contacts: {len(contact_list)} contacts")
    print("=" * 35)

#   Run it
list_contacts(contacts)
delete_contact(contacts, "Arnold Heather")
delete_contact(contacts, "John Smith")
list_contacts(contacts)
    