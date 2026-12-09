
contacts = {
    "ABC Book Store": {
        "phone": "9876543210",
        "city": "Chennai"
    },
    "XYZ Book Store": {
        "phone": "9876501234",
        "city": "Madurai"
    },
    "PQR Book Store": {
        "phone": "9876512345",
        "city": "Coimbatore"
    }
}

# Search contact by store name
name = input("Enter store name to search: ")

if name in contacts:
    print("\nContact Found!")
    print("Store Name:", name)
    print("Phone:", contacts[name]["phone"])
    print("City:", contacts[name]["city"])
else:
    print("Contact not found!")
