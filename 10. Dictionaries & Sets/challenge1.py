# Challenge:
# Build a contact manager backed by a dictionary (name -> phone number). Offer a menu that loops until the user exits:

# • Add a contact
# • Search by name
# • Delete a contact
# • Show all contacts

# Handle the "contact not found" case cleanly instead of crashing.

# Example:
# > add    Rahul 9876543210
# > add    Priya 9123456780
# > search Rahul   -> Rahul: 9876543210
# > delete Priya   -> Deleted Priya
# > show           -> Rahul: 9876543210

# Hint: use .get() so a missing name returns None instead of raising a KeyError.

# Solution:
contacts = {
  "Atif" : 9999999999,
  "Shaan" : 8888888888,
  "Firoz" : 7777777777,
  "Amin" : 6666666666
}

running = True

while running:
  print("\nChoose Your Operation with integer.")
  user_opt = int(input(f"1) Add  2) Search  3) Delete  4) Show All  5) Exit\n"))

  if user_opt == 1:
    new_name = input(f"Enter Name:\n")
    new_contact = int(input(f"Enter Contact Number:\n"))
    contacts[new_name] = new_contact
    print(f"Updated List: {contacts}")

  elif user_opt == 2:
    search_name = input(f"Enter Name:\n")
    print(contacts.get(search_name, "Contact not found."))

  elif user_opt == 3:
    delete_name = input(f"Enter Name:\n")
    deleted_value = contacts.pop(delete_name)
    print(deleted_value)

  elif user_opt == 4:
    for name, number in contacts.items():
      print(f"{name}: {number}")

  elif user_opt == 5:
    print(f"Exiting Program...")
    running = False
