# Hotel Management System

## Project Purpose

This project is a Hotel Management System developed using Python. It allows hotel staff to manage rooms, guests, and reservations through a simple interface.

The system can register guests, make reservations, check guests in and out, view room information, and calculate bills. All data is stored in CSV files, allowing information to be saved even after the program is closed.

This project was developed for the B100 Introduction to Computer Programming with Python module. The aim was to apply the programming concepts learned throughout the course by building a practical working system and i choose (hotel management system). The project uses multiple classes, methods, loops, conditional statements, file handling, exception handling, and separate Python files, all accessible through a simple interface.

---

## Key Features

- View all hotel rooms with their type, price, and current status.
- Register guests with validation for names, phone numbers, and email address.
- Create reservations with date validation.
- Prevent double-booking of same rooms.
- Check guests in and out according to reservation rules.
- View all reservations.
- Calculate guest bills depending on the number of nights stayed.
- Save and load data automatically using CSV files.

---

## Project Files

| File | Sole Purpose |
|--------|----------|
| `main.py` | Starts the program and displays the main menu |
| `hotel.py` | Manages rooms, guests, reservations, and CSV file operations |
| `guest.py` | Stores guest information and validates guest details |
| `room.py` | Stores room information and room status |
| `reservation.py` | Handles reservations, date validation, and bill calculation |
| `rooms.csv` | Contains the hotel's room data |
| `guests.csv` | Stores guest information |
| `reservations.csv` | Stores reservation information |

---

## Installation

1. Download or clone the project from GitHub.
2. Make sure all Python files (.py) and CSV files (rooms.csv, guests.csv, and reservations.csv) are located in the same folder.
3. Ensure Python 3.7 or newer is installed on your computer

---

## How to Run the Program

1. Open the project folder.
2. Run main.py.
3. Follow the menu options displayed on the screen.
- Important: Keep all CSV files in the same folder as the Python files so the program can save and load data correctly.
---

## Example Usage

### Main Menu

```text
========== MAIN MENU ==========
1. View Rooms
2. Register Guest
3. Make Reservation
4. Check In
5. Check Out
6. View Reservations
7. Calculate Bill
8. Exit
```

### Registering a Guest

```text
Enter guest name: test
Enter phone number: 0176123456
Enter email: test@gmail.com

Welcome, test! Registration completed successfully.

Guest ID: 1
Name: test
Phone: 0176123456
Email: test@gmail.com
```

### Making a Reservation

```text
Enter room number: 101
Enter guest ID: 1
Enter check-in date (YYYY-MM-DD): 2026-12-20
Enter check-out date (YYYY-MM-DD): 2026-12-23

Your reservation has been successfully created!

Reservation ID: 1
Guest: test
Room: 101
Check-in: 2026-12-20
Check-out: 2026-12-23
Status: Confirmed
```

### Bill Calculation

```text
Total Bill: €297.0
```

For a stay of 3 nights in a room costing €99.00 per night.

---

## Requirements

Python 3.7 or newer
- The project uses only standard Python libraries (csv, os, and datetime), so no extra packages need to be installed.

---

## Notes

- Guest names can contain letters and spaces only.
- Phone numbers can contain digits only.
- Reservations cannot currently be edited or cancelled.
- Data is stored using CSV files, making the system good for small projects and learning purposes.

---

## Future Improvements

- Edit or cancel reservations
- Update guest information
- Search rooms by type or availability
- Use a database instead of CSV files
- Add automated testing
- Create a graphical user interface (GUI)

---

## Author

Created by Abdul Wahaj Mohsin for the B100 Introduction to Computer Programming with Python module.
