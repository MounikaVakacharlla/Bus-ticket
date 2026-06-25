# Bus Ticket Booking Application

def book_ticket():
    print("\n--- Book Ticket ---")

    name = input("Enter Passenger Name: ")
    source = input("Enter Source: ")
    destination = input("Enter Destination: ")
    seats = int(input("Enter Number of Seats: "))

    print("\n===== TICKET DETAILS =====")
    print(f"Passenger Name : {name}")
    print(f"Source         : {source}")
    print(f"Destination    : {destination}")
    print(f"Seats Booked   : {seats}")
    print("Booking Status : Confirmed")
    print("==========================\n")


while True:
    print("===== BUS TICKET BOOKING SYSTEM =====")
    print("1. Book Ticket")
    print("2. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        book_ticket()

    elif choice == "2":
        print("Thank you for using Bus Ticket Booking System!")
        break

    else:
        print("Invalid Choice! Please try again.\n")
