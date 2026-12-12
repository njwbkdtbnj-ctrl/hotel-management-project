# Room class: stores a hotel room's details and its current status.
class Room:

    def __init__(self, room_number, room_type, price):
        self.room_number = room_number
        self.room_type = room_type
        self.price = price
        # Every new room starts as Available.
        self.status = "Available"
    # Print the details of the room.
    def display_room(self):
        print("Room Number:", self.room_number)
        print("Room Type:", self.room_type)
        print("Price:", self.price)
        print("Status:", self.status)


# Extra method: returns True if the room is available.
# Not used in the menu, because has_conflict in Hotel checks dates instead.
    def check_availability(self):
        if self.status == "Available":
            return True
        else:
            return False
    # Change the room status (Available, Reserved or Occupied).
    def update_status(self, new_status):
        self.status = new_status


# Extra method: lets the hotel change a room's price per night.
# Not connected to the menu yet.
    def change_price(self, new_price):
        self.price = new_price
