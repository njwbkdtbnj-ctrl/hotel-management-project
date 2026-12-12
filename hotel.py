import csv
import os
from guest import Guest
from reservation import Reservation
from room import Room
from datetime import date

# Creates a blueprint for the hotel, which contains rooms, guests, and reservations.
class Hotel:
    def __init__(self, hotel_name):
        self.hotel_name = hotel_name
        self.rooms = []
        self.guests = []
        self.reservations = []

    # Extra method: adds a room to the hotel and saves it to rooms.csv.
    # Useful for creating more rooms later the menu does not call it.
    def add_room(self, room):
        self.rooms.append(room)
        self.save_room(room)
    # Takes a Guest object. Called in main.py option 2. saves to memory but not to guests.csv.
    def register_guest(self, guest):
        self.guests.append(guest)
    # Saves a guest to guests.csv. Called in main.py option 2 after validating the details.
    def save_guest(self, guest):
        
        # Double-check if guests.csv already exists so the header is only written once.
        # If the file doesn't exist, write the header now.
        file_exists = os.path.exists("guests.csv")
        
        # Open guests.csv and add new data at the end without deleting existing data
        with open("guests.csv", "a", newline="") as file:
            # Create a CSV writer so we can write rows to the file
            writer = csv.writer(file)

            if not file_exists:
                # Write the column headings
                writer.writerow(["Guest ID", "Name", "Phone", "Email"])
            # Finally write the guest's details as a new row in the CSV file
            writer.writerow([
                guest.guest_id,
                guest.name,
                guest.phone,
                guest.email
            ])
    # loads guests from guests.csv into memory after the program is restarted.
    def load_guests(self):
        try:
            # Open guests.csv for reading.
            with open("guests.csv", "r", newline="") as file:
                # Create a CSV reader to read rows from the file.
                reader = csv.reader(file)
                # Skips the header row (Guest ID, Name, Phone, Email).
                next(reader)
                # Creates a Guest object using the data from the row
                for row in reader:
                    guest = Guest(
                        int(row[0]),
                        row[1],
                        row[2],
                        row[3]
                    )
                    # Add the guest object to the guests list
                    self.guests.append(guest)

        # If guests.csv does not exist, start with an empty guest list.
        except FileNotFoundError:
            print("Guest file not found. Starting with an empty guest list.")
    
    
    def load_reservations(self):
        try:
            # Open reservations.csv for reading.
            with open("reservations.csv", "r", newline="") as file:
                # Create a CSV reader
                reader = csv.reader(file)
                # skips the header row. 
                next(reader)

                # Read each reservation row
                for row in reader:
                    # Skips empty rows. 
                    if not row:
                        continue
                    # Extract reservation, guest, and room IDs from the row
                    reservation_id = int(row[0])
                    guest_id = int(row[1])
                    room_number = int(row[2])
                    # Finds the guest object that matches guest_id.
                    guest = next(
                        (g for g in self.guests if g.guest_id == guest_id),
                        None
                    )
                    # Finds the room object that matches room_number.
                    room = next(
                        (r for r in self.rooms if r.room_number == room_number),
                        None
                    )
                    # Continue only if both guest and room were found.
                    if guest is not None and room is not None:
                        # Recreate the reservation object from file data
                        reservation = Reservation(
                            reservation_id,
                            guest,
                            room,
                            row[3],
                            row[4]
                        )
                        # Restore the reservation status
                        reservation.status = row[5]

                        if reservation.status == "Confirmed":
                            room.update_status("Reserved")
                        elif reservation.status == "Checked In":
                            room.update_status("Occupied")
                        elif reservation.status == "Checked Out":
                            room.update_status("Available")
                        # Add reservation back into the reservations list
                        self.reservations.append(reservation)
        
        # Start with an empty reservations list if file is missing
        except FileNotFoundError:
            print("Reservation file not found. Starting with empty reservations.")

    def load_rooms(self):
        self.rooms = []

        try:
            # Open rooms.csv for reading
            with open("rooms.csv", "r", newline="") as file:
                # Create a CSV reader
                reader = csv.reader(file)
                # Skip the header row
                next(reader)
                # Store rooms temporarily and avoid duplicates
                loaded_rooms = {}

                # Read each room row from the file
                for row in reader:
                    # Create a Room object from the row data
                    room = Room(
                        int(row[0]),
                        row[1],
                        float(row[2])
                    )
                    # Restore the room status
                    room.status = row[3]
                    # Save room using room number as the key
                    loaded_rooms[room.room_number] = room

                self.rooms = list(loaded_rooms.values())
        # Display a message if rooms.csv does not exist
        except FileNotFoundError:
            print("Rooms file not found.")  

    # Add one reservation to the end of reservations.csv.
    # Checks if the file already exists so the header is only written once.
    def save_reservation(self, reservation):
        file_exists = os.path.exists("reservations.csv")

        with open("reservations.csv", "a", newline="") as file:
            writer = csv.writer(file)

            if not file_exists:
                writer.writerow([
                    "Reservation ID",
                    "Guest ID",
                    "Room Number",
                    "Check-in",
                    "Check-out",
                    "Status",
                    "Total Cost"
                ])
            # Saves only the guest ID and room number, not the objects.
            writer.writerow([
                reservation.reservation_id,
                reservation.guest.guest_id,
                reservation.room.room_number,
                reservation.check_in_date,
                reservation.check_out_date,
                reservation.status,
                reservation.calculate_cost()
            ])    
    
    # Updates the status of an existing reservation in the CSV file.
    # Finds the reservation using ID, changes its status and saves the updated information back to reservations.csv.
    def update_reservation(self, reservation):
        rows = []

        with open("reservations.csv", "r", newline="") as file:
            reader = csv.reader(file)
            rows = list(reader)

        for row in rows[1:]:
            if not row:
                continue

            if int(row[0]) == reservation.reservation_id:
                row[5] = reservation.status

        with open("reservations.csv", "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerows(rows)
    
    # Saves all room details into rooms.csv.
    # Updates the file with the latest room information and status.
    def save_room(self, room):
        with open("rooms.csv", "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Room Number", "Room Type", "Price", "Status"])

            for current_room in self.rooms:
                writer.writerow([
                    current_room.room_number,
                    current_room.room_type,
                    current_room.price,
                    current_room.status
                ])

    # Checks if the reservation dates are valid.
    # Calls has_conflict to check if the room is already reserved for those dates.
    # If everything is valid, confirms and adds the reservation.
    def make_reservation(self, reservation):
        if not reservation.validate_dates():
            return False

        if self.has_conflict(reservation):
            print("Room is already reserved for those dates.")
            return False

        if reservation.confirm_booking():
            self.reservations.append(reservation)
            self.save_room(reservation.room)
            return True

        return False
    
    # Checks if the reservation is confirmed and the check-in date is valid.
    # Changes the reservation status to Checked In.
    # Marks the room as Occupied and updates the CSV files.
    def check_in(self, reservation):
        if reservation.status != "Confirmed":
            print("Reservation is not confirmed.")
            return

        check_in_date = date.fromisoformat(reservation.check_in_date)

        if date.today() < check_in_date:
            print("Too early to check in.")
            return

        if date.today() >= date.fromisoformat(reservation.check_out_date):
            print("Reservation has already reached its checkout date.")
            return

        reservation.status = "Checked In"
        reservation.room.update_status("Occupied")
        self.save_room(reservation.room)
        self.update_reservation(reservation)
        print("Guest checked in successfully.")

    # Checks if the guest has checked in and the checkout date has arrived.
    # Changes the reservation status to Checked Out.
    # Marks the room as Available and updates the CSV files.
    def check_out(self, reservation):
        if reservation.status != "Checked In":
            print("Guest has not checked in.")
            return

        check_out_date = date.fromisoformat(reservation.check_out_date)

        if date.today() < check_out_date:
            print("Checkout date has not arrived yet.")
            return

        reservation.status = "Checked Out"
        reservation.room.update_status("Available")
        self.save_room(reservation.room)
        self.update_reservation(reservation)
        print("Guest checked out successfully.")
    
    # Checks if there are any rooms available in the system.
    # Displays the details of all rooms.
    def display_rooms(self):
        if not self.rooms:
            print("No rooms available.")
            return

        print("\nAvailable Hotel Rooms:")

        for room in self.rooms:
            room.display_room()
            print("--------------------")

    def display_reservations(self):
        if not self.reservations:
            print("No reservations found.")
            return

        for reservation in self.reservations:
            reservation.display_reservation()

    # Prevents double-booking the same room.
    # Checks existing reservations for overlapping dates.
    # Ignores cancelled and checked-out reservations.
    def has_conflict(self, reservation):
        new_start = date.fromisoformat(reservation.check_in_date)
        new_end = date.fromisoformat(reservation.check_out_date)

        for existing in self.reservations:
            if existing.room.room_number != reservation.room.room_number:
                continue

            if existing.status in ["Cancelled", "Checked Out"]:
                continue

            old_start = date.fromisoformat(existing.check_in_date)
            old_end = date.fromisoformat(existing.check_out_date)

            if new_start < old_end and new_end > old_start:
                return True

        return False