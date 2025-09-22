
print("WELCOME TO MINI TRAVELS")

stops = ["A", "B", "C", "D", "E"]
print(f"stops available in this bus:{stops}")

# Seats
print("Seats")
for i in range(1, 21, 4):
    print(i, i + 1, "||", i + 2, i + 3)


booked_seat = {}
count = 0
total_fare = 0 
import datetime

def calculate_fare(departure, destination):
    return (stops.index(destination) - stops.index(departure)) * 100

while True:

    departure = input("enter your starting point [A,B,C,D,E]: ").upper()

    destination = input("enter your destination [A,B,C,D,E]: ").upper()
    
    
    if departure not in stops or destination not in stops:
        print("Invalid stop entered.")
        continue


    if stops.index(departure) >= stops.index(destination):
        print("Sorry ,its a one way bus. Destination must come after departure.")
        continue


    seat_input = input("Choose a seat number (1-20): ")

    if  not seat_input.isdigit() or  not (1 <= int(seat_input) <=20) :
        print("Invalid seat number.")
        continue

    seat = int(seat_input)

    # overlap 
    flag = False
    if seat in booked_seat:
        for prev_dep, prev_dest in booked_seat[seat]:
            dep_index = stops.index(departure)
            dest_index = stops.index(destination)
            prev_dep_index = stops.index(prev_dep)
            prev_dest_index = stops.index(prev_dest)

            if dep_index < prev_dest_index and dest_index > prev_dep_index:
                flag = True
                break

    if flag == False:  
        if seat not in booked_seat:
            booked_seat[seat] = []
        booked_seat[seat].append((departure, destination))

        print(f"Seat {seat} booked successfully from {departure} to {destination}!")

        print("Thank you for choosing MINI TRAVELS")
        
    # fare
        fare = calculate_fare(departure, destination)
        total_fare += fare
        count += 1

        print("FARE = " , total_fare)

    else:
        print(f"Sorry, seat {seat} is already booked .")

    again = input("Do you want to book another ticket? (Y/N): ").upper()

    if again != 'Y':

        print(f"Total fare for your bookings is {total_fare}")

        #cancel booking
        cancel = input("Do you want to cancel the bookings (yes/no)? ").strip().upper()
        if cancel == "YES":
            cancel_seat = int(input("Enter the seat number to cancel: ").strip())
            if cancel_seat in booked_seat:
                cancel_from = input("Enter departure point: ").strip().upper()
                cancel_to = input("Enter destination point: ").strip().upper()
            
                if (cancel_from, cancel_to) in booked_seat[cancel_seat]:
                    booked_seat[cancel_seat].remove((cancel_from, cancel_to))
                    fare_to_remove = calculate_fare(cancel_from, cancel_to)
                    total_fare -= fare_to_remove
                    print(total_fare)
                    print("Your seat is cancelled.")
                    if not booked_seat[cancel_seat]:
                        del booked_seat[cancel_seat]  
                else:
                    print("This seat is not booked for the given route.")


#payment
        payment = input("have you paid the fare??(yes/no)").strip().upper()

        if payment=="YES":
            print("Payment confirmed!")
            booking_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            print("\n BOOKING INFORMATION ")
            print(f"Booking Time: {booking_time}")
            print(f"Total Fare: ₹{total_fare}")
            print("Seat Details:")
            for s, routes in booked_seat.items():
                if routes:
                    print(f"Seat {s}: {routes}")

            print("THANK YOU FOR CHOOSING US!!!!")
        else:
            print("payment not confirmed.you have to pay to reserve / get your seat.")
        print("HAVE A GOOD DAY ! .... \nEXIT")
        break


    
