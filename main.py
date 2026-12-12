# Main program for the Hotel Management System
# Shows a menu and passes each choice to the Hotel, Guest and Reservation classes
from guest import Guest
from reservation import Reservation
from hotel import Hotel

# Creates the hotel and load saved data from the CSV files
hotel = Hotel("GISMA Palace Hotel")

hotel.load_rooms()
hotel.load_guests()
hotel.load_reservations() 

# Welcome message
print("\n=====================================")
print(" Welcome to", hotel.hotel_name)
print(" Hotel Management System")
print("=====================================")

# Main menu loop
# This loop shows the menu again and again until the user chooses Exit
while True:

    print("\n========== MAIN MENU ==========")
    print("1. View Rooms")
    print("2. Register Guest")
    print("3. Make Reservation")
    print("4. Check In")
    print("5. Check Out")
    print("6. View Reservations")
    print("7. Calculate Bill")
    print("8. Exit")

    choice = input("Choose an option: ").strip()

    # Run the action that matches the user's choice
    # View rooms
    if choice == "1":

        hotel.display_rooms()

    # Register guest
    elif choice == "2":

        print("\n--- Guest Registration ---")

        guest_name = input("Enter guest name: ")

        if not guest_name.replace(" ", "").isalpha():
            print("Invalid name. Please use letters only.")
            continue

        guest_phone = input("Enter phone number: ")

        if not guest_phone.isdigit():
            print("Invalid phone number. Please enter digits only.")
            continue

        guest_email = input("Enter email: ")
        
        # The guest ID is the number of registered guests plus one
        guest = Guest(
            len(hotel.guests) + 1,
            guest_name,
            guest_phone,
            guest_email
        )
        
        # Saves the guest only if the details are valid
        if guest.validate_details():
            hotel.register_guest(guest)
            hotel.save_guest(guest)

            print(f"\nWelcome, {guest_name}! Registration completed successfully.")
            guest.display_guest()

        else:
            print("Registration failed. Please check the details and try again.")

    # Makes the reservation
    elif choice == "3":

        if not hotel.guests:
            print("Please register a guest before making a reservation.")
            continue

        print("\n--- Make a Reservation ---")

        hotel.display_rooms()

        # .strip() removes any leading or trailing whitespace from the input.
        room_number = input("Enter a room number: ").strip()

        if not room_number.isdigit():
            print("Please enter a valid room number.")
            continue

        room_number = int(room_number)

        selected_room = None

        # Search the room list for the room the user entered
        for room in hotel.rooms:
            if room.room_number == room_number:
                selected_room = room
                break

        if selected_room is None:
            print("Sorry, that room number does not exist.")
            continue

        print("\nRegistered Guests:")
        for guest in hotel.guests:
            print(guest.guest_id, guest.name)

        guest_id = input("Enter guest ID: ").strip()

        if not guest_id.isdigit():
            print("Invalid guest ID.")
            continue

        selected_guest = next(
            (g for g in hotel.guests if g.guest_id == int(guest_id)),
            None #Returns None if no guest is found with the given ID instead of crashing.
        )

        if selected_guest is None:
            print("Guest not found.")
            continue

        check_in = input("Enter your check-in date (YYYY-MM-DD): ").strip()
        check_out = input("Enter your check-out date (YYYY-MM-DD): ").strip()

        if hotel.reservations:
            # The new ID is the highest existing ID plus one
            reservation_id = max(
                r.reservation_id for r in hotel.reservations
            ) + 1
        else:
            reservation_id = 1

        reservation = Reservation(
        reservation_id,
        selected_guest,
        selected_room,
        check_in,
        check_out
        )

        # make_reservation checks the dates and conflicts. Save only if it succeeds
        if hotel.make_reservation(reservation):
            hotel.save_reservation(reservation)

            print("\nYour reservation has been successfully created!")
            reservation.display_reservation()

    # Checks in the guest and updates the room status to "Occupied"
    elif choice == "4":
        if not hotel.reservations:
            print("There is no reservation available yet.")
        # Shows all reservations so the user can pick an ID.
        else:
            for reservation in hotel.reservations:
                print(reservation.reservation_id, reservation.guest.name,
                  reservation.room.room_number)
            # The ID must be a number or it will show a message to not let the program crash.
            try:
                reservation_id = int(input("Enter reservation ID: "))
            except:
                print("Invalid ID. Please enter numbers only.")
                continue

            reservation = next(
                (r for r in hotel.reservations
                if r.reservation_id == reservation_id),
                None
                )

            if reservation is None:
                print("Reservation is invalid .")
            else:
                hotel.check_in(reservation)

    # Checks out the guest
    elif choice == "5":
        if not hotel.reservations:
            print("There is no reservation available yet.")
        else:
            for reservation in hotel.reservations:
                print(reservation.reservation_id, reservation.guest.name,
                      reservation.room.room_number)
            # The ID must be a number or it will show a message to not let the program crash.
            try:
                reservation_id = int(input("Enter reservation ID: "))
            except:
                print("Invalid ID. Please enter numbers only.")
                continue

            reservation = next(
                (r for r in hotel.reservations
                if r.reservation_id == reservation_id),
                None
                )

            if reservation is None:
                print("Reservation is invalid.")
            else:
                hotel.check_out(reservation)


    # displays all the reservations in the system, including guest name, room number,
    # check-in and check-out dates, status, and total cost.
    elif choice == "6":

        hotel.display_reservations()

    # Calculates the total bill of the guest's stay, based on the room price and the number of nights.
    elif choice == "7":
        if not hotel.reservations:
            print("No reservation available.")
        else:
            for reservation in hotel.reservations:
                print(
                    reservation.reservation_id,
                    reservation.guest.name,
                    reservation.room.room_number
                )
            # The ID must be a number or it will show a message to not let the program crash.
            try:
                reservation_id = int(input("Enter reservation ID: "))
            except:
                print("Invalid ID. Pleaseenter numbers only.")
                continue
            reservation = next(
                (
                    r for r in hotel.reservations
                    if r.reservation_id == reservation_id),
                None
                )

            if reservation is None:
                print("Reservation is invalid.") 
            else:
                total = reservation.calculate_cost()
                print("Total Bill is €",total)
    
    # Exits the loop.
    elif choice == "8":
    
        print("\nThank you for choosing", hotel.hotel_name)
        print("We hope to welcome you again!")
        break
    else:

        print("Invalid option. Please select a number from the menu.")
