"""Hotel Management System
Concepts: conditional statements, loops, functions, operators, OOP.
"""

GST_RATE = 0.12


class Room:
    PRICES = {"Standard": 1500, "Deluxe": 2500, "Suite": 4500}

    def __init__(self, number, room_type):
        self.number = number
        self.room_type = room_type
        self.price = self.PRICES[room_type]
        self.guest = None  # None means vacant

    def is_available(self):
        return self.guest is None

    def __str__(self):
        status = "Available" if self.is_available() else f"Occupied by {self.guest}"
        return f"Room {self.number} | {self.room_type:<8} | Rs.{self.price}/night | {status}"


class Hotel:
    def __init__(self, name):
        self.name = name
        self.rooms = []
        self.revenue = 0
        self._create_rooms()

    def _create_rooms(self):
        for number in range(101, 111):  # loop builds 10 rooms
            if number <= 104:
                kind = "Standard"
            elif number <= 108:
                kind = "Deluxe"
            else:
                kind = "Suite"
            self.rooms.append(Room(number, kind))

    def find_room(self, number):
        for room in self.rooms:
            if room.number == number:
                return room
        return None

    def show_rooms(self, only_available=False):
        for room in self.rooms:
            if not only_available or room.is_available():
                print(room)

    def book_room(self, number, guest):
        room = self.find_room(number)
        if room is None:
            print("Room does not exist.")
        elif not room.is_available():
            print("Room already occupied.")
        else:
            room.guest = guest
            print(f"Room {number} booked for {guest}.")

    def checkout(self, number, nights):
        room = self.find_room(number)
        if room is None or room.is_available():
            print("No active booking for that room.")
            return
        if nights < 1:
            print("Nights must be at least 1.")
            return
        subtotal = room.price * nights
        gst = subtotal * GST_RATE
        total = subtotal + gst
        discount = total * 0.10 if nights >= 5 else 0  # long-stay discount
        total -= discount
        print(f"\n----- BILL: {self.name} -----")
        print(f"Guest: {room.guest} | Room {number} ({room.room_type})")
        print(f"{nights} night(s) x Rs.{room.price} = Rs.{subtotal}")
        print(f"GST (12%): Rs.{gst:.2f}")
        if discount:
            print(f"Long-stay discount (10%): -Rs.{discount:.2f}")
        print(f"TOTAL: Rs.{total:.2f}")
        self.revenue += total
        room.guest = None

    def report(self):
        occupied = sum(1 for r in self.rooms if not r.is_available())
        print(f"Occupied: {occupied}/{len(self.rooms)} | Revenue so far: Rs.{self.revenue:.2f}")


def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Enter a number.")


def main():
    hotel = Hotel("Sunrise Grand Hotel")
    while True:
        print(f"\n--- {hotel.name.upper()} ---")
        print("1. All Rooms\n2. Available Rooms\n3. Book Room\n4. Checkout & Bill\n5. Report\n6. Exit")
        choice = input("Choose option: ").strip()
        if choice == "1":
            hotel.show_rooms()
        elif choice == "2":
            hotel.show_rooms(only_available=True)
        elif choice == "3":
            hotel.book_room(read_int("Room number: "), input("Guest name: "))
        elif choice == "4":
            hotel.checkout(read_int("Room number: "), read_int("Nights stayed: "))
        elif choice == "5":
            hotel.report()
        elif choice == "6":
            print("Thank you!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
