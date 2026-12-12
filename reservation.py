# Reservation class books a room for a guest between two dates
class Reservation:

    def __init__(self, reservation_id, guest, room, check_in_date, check_out_date):
        self.reservation_id = reservation_id
        self.guest = guest
        self.room = room
        self.check_in_date = check_in_date
        self.check_out_date = check_out_date
        # A new reservation is Pending until it is confirmed.
        self.status = "Pending"
    
    # Checks the date format and that check-in is not in the past.
    # Checks if check-out is after check-in. Returns True or False.
    def validate_dates(self):
        from datetime import datetime, date

        try:
            check_in = datetime.strptime(
                self.check_in_date, "%Y-%m-%d"
            ).date()

            check_out = datetime.strptime(
                self.check_out_date, "%Y-%m-%d"
            ).date()
       
        # Wrong format or an impossible date such as 2026-02-31.
        except ValueError:
            print("Invalid date. Use YYYY-MM-DD.")
            return False
        # Dates need two digits for month and day, like 2026-02-05.
        if len(self.check_in_date) != 10 or len(self.check_out_date) != 10:
            print("Invalid date. Use YYYY-MM-DD with two digits for month and day.")
            return False
        
        if check_in < date.today():
            print("Check-in cannot be in the past.")
            return False

        if check_out <= check_in:
            print("Check-out must be after check-in.")
            return False

        return True
    
    # Total cost = number of nights X price per night.
    def calculate_cost(self):
        from datetime import datetime

        date_format = "%Y-%m-%d"

        check_in = datetime.strptime(self.check_in_date, date_format)
        check_out = datetime.strptime(self.check_out_date, date_format)
        
        # Subtracting two dates gives the number of days between them.
        nights = (check_out - check_in).days

        return nights * self.room.price
    # Confirm the booking if the dates are valid, and reserve the room.
    def confirm_booking(self):

        if not self.validate_dates():
            return False

        self.status = "Confirmed"
        self.room.update_status("Reserved")
        return True

# Extra method: cancels a reservation that has not been checked in yet.
# Not connected to the menu yet (it does not change reservations.csv).
    def cancel_booking(self):
        if self.status == "Checked In":
            print("Cannot cancel a reservation after check-in.")
            return

        self.status = "Cancelled"
        self.room.update_status("Available")
    
    # Confirm the booking if the dates are valid, and reserve the room.
    def display_reservation(self):
        print("Reservation ID:", self.reservation_id)
        print("Guest:", self.guest.name)
        print("Room:", self.room.room_number)
        print("Check-in:", self.check_in_date)
        print("Check-out:", self.check_out_date)
        print("Status:", self.status)
