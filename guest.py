# Guest class stores a guest's details and checks that they are valid.
class Guest:

    def __init__(self, guest_id, name, phone, email):
        self.guest_id = guest_id
        self.name = name
        self.phone = phone
        self.email = email
    # Print the details of this guest.
    def display_guest(self):
        print("Guest ID:", self.guest_id)
        print("Name:", self.name)
        print("Phone:", self.phone)
        print("Email:", self.email)


    # Extra method: updates a guest's phone number in memory.
    # Not connected to the menu yet (it does not change guests.csv).
    def update_phone(self, new_phone):
        self.phone = new_phone


    # Extra method: updates a guest's email in memory.
    # Not connected to the menu yet (it does not change guests.csv).
    def update_email(self, new_email):
        self.email = new_email

    # Return True if name, phone and email are valid. Otherwise print the problem and return False.
    def validate_details(self):

        # Name can contain letters and spaces only.
        if not self.name.replace(" ", "").isalpha():
            print("Name must contain letters only.")
            return False
        # Phone can contain digits only.
        if not self.phone.isdigit():
            print("Phone number must contain numbers only.")
            return False
        # Email can have exactly one "@" split into username and domain.
        email_parts = self.email.split("@")

        if len(email_parts) != 2:
            print("Invalid email address.")
            return False

        username = email_parts[0]
        domain = email_parts[1]
        # The username must not be empty and the domain needs a dot.
        if username == "" or "." not in domain:
            print("Invalid email address.")
            return False

        domain_parts = domain.split(".")

        if len(domain_parts) < 2:
            print("Invalid email address.")
            return False
        # No empty parts which would mean dots in the wrong place.
        if any(part == "" for part in domain_parts):
            print("Invalid email address.")
            return False
        # The ending (for example com) must be at least 2 letters.
        if not domain_parts[-1].isalpha() or len(domain_parts[-1]) < 2:
            print("Invalid email address.")
            return False
        # No spaces are allowed anywhere in the email.
        if " " in self.email:
            print("Invalid email address.")
            return False

        return True
