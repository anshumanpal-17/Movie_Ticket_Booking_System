import csv
import os

# Movie Ticket Booking System
# Ticket Price = Rs. 200 per seat

TICKET_PRICE = 200
ROWS = ["A", "B", "C"]
SEAT_NUMBERS = range(1, 6)
FILE_NAME = "bookings.txt"

# Create an empty seat map
def create_seat_map():
    return {
        row + str(num): None
        for row in ROWS
        for num in SEAT_NUMBERS
    }


# Load bookings from file
def load_bookings():
    seats = create_seat_map()

    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r", newline="") as file:
                reader = csv.reader(file)

                for row in reader:
                    if len(row) == 2:
                        seat, name = row

                        if seat in seats and seats[seat] is None:
                            seats[seat] = name

        except (OSError, csv.Error):
            print("Error loading bookings file.")

    return seats


# Save bookings to file
def save_bookings(seats):
    try:
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)

            for seat, name in seats.items():
                if name is not None:
                    writer.writerow([seat, name])

    except OSError:
        print("Error saving bookings file.")


# Validate seat number
def validate_seat(seat):
    seat = seat.upper().strip()

    if len(seat) != 2:
        return False

    row = seat[0]
    number = seat[1]

    return row in ROWS and number in "12345"


# Book a seat
def book_seat(seats):
    seat = input("Enter seat number (A1 to C5): ").upper().strip()

    if not validate_seat(seat):
        print("Invalid seat. Rows are A to C and seat numbers are 1 to 5.")
        return

    if seats[seat] is not None:
        print(f"Seat {seat} is already booked.")
        return

    name = input("Enter passenger name: ").strip()

    if not name:
        print("Name cannot be empty.")
        return

    seats[seat] = name

    amount = TICKET_PRICE

    save_bookings(seats)

    print(f"Seat {seat} booked for {name}. Amount: {amount}")

    remaining = sum(1 for name in seats.values() if name is None)

    if remaining == 0:
        print("Seats left: 0")
        print("Show is now housefull.")


# Cancel a booking
def cancel_booking(seats):
    seat = input("Enter seat number to cancel: ").upper().strip()

    if not validate_seat(seat):
        print("Invalid seat. Rows are A to C and seat numbers are 1 to 5.")
        return

    if seats[seat] is None:
        print(f"Seat {seat} is not booked.")
        return

    name = seats[seat]
    seats[seat] = None

    save_bookings(seats)

    print(f"Booking for {name} at seat {seat} has been cancelled.")
    print("Refund amount:", TICKET_PRICE)


# Display seat map
def display_seat_map(seats):
    print("\nMOVIE SEAT MAP")

    print("       1  2  3  4  5")

    for row in ROWS:
        print("Row " + row + ": ", end="")

        for num in SEAT_NUMBERS:
            seat = row + str(num)

            if seats[seat] is not None:
                print(" X ", end="")
            else:
                print(" _ ", end="")

        print()

    remaining = sum(1 for name in seats.values() if name is None)

    print("\nSeats left:", remaining)

    if remaining == 0:
        print("Show is now housefull.")

    print("====================================")


# Display booking details
def display_bookings(seats):
    print("\nBOOKING DETAILS ")

    found = False

    for seat, name in seats.items():
        if name is not None:
            print(f"Seat {seat} - {name}")
            found = True

    if not found:
        print("No bookings available.")

    print("======================================")


# Main menu
def main():
    seats = load_bookings()
    print("     MOVIE TICKET BOOKING SYSTEM")

    while True:
        print("\nMENU")
        print("1. Book Ticket")
        print("2. Cancel Booking")
        print("3. Seat Map")
        print("4. View Booking Details")
        print("5. Exit")

        choice = input("Enter your menu option: ").strip()

        if choice == "1":
            book_seat(seats)

        elif choice == "2":
            cancel_booking(seats)

        elif choice == "3":
            display_seat_map(seats)

        elif choice == "4":
            display_bookings(seats)

        elif choice == "5":
            save_bookings(seats)
            print("Thank you for using Movie Ticket Booking System!")
            break

        else:
            print("Invalid menu option. Please select 1 to 5.")


# Program execution
if __name__ == "__main__":
    main()