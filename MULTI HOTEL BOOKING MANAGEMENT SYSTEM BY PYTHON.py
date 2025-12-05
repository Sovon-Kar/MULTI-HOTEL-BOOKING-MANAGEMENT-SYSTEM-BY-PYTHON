import pickle
import os
import datetime

HOTELS_FILE="HOTELS.dat"
ROOMS_FILE="ROOMS.dat"
BOOKINGS_FILE="BOOKINGS.dat"

class Hotel:
    def __init__(self,hotel_id,name,address):
        self.name=name
        self.id=hotel_id
        self.address=address
    def display(self):
        print(f"ID_no.{self.id}      NAME - {self.name}           ADDRESS - {self.address}\t")
        
class Room:
    def __init__(self, hotel_id, number, room_type, price, description):
        self.hotel_id=hotel_id
        self.number=number
        self.room_type=room_type
        self.price=float(price)
        self.description=description
    def display(self):
        print(f"HotelId-{self.hotel_id}\tRoom-{self.number}\tType-{self.room_type}\tPrice-{self.price}/night\tDescription={self.description}")
        
class Booking:
    def __init__(self,booking_id,room_number,room_type,guest_name,guest_number,check_in,check_out):
        self.booking_id=booking_id
        self.room_number=room_number
        self.room_type=room_type
        self.guest_name=guest_name
        self.guest_number=guest_number
        self.check_in_date=check_in
        self.check_out_date=check_out
    def display(self):
        print(f"Booking_id={self.booking_id}")
        print(f"Room_number={self.room_number}")
        print(f"Room_type={self.room_type}")
        print(f"Guest Name={self.guest_name}")
        print(f"Guest Number={self.guest_number}")
        print(f"Check in date={self.check_in_date}")
        print(f"Check out date={self.check_out_date}")
def add_hotel():
    hotel_id=int(input("Enter Hotel Id:"))
    found=False
    if os.path.exists(HOTELS_FILE):
        with open(HOTELS_FILE, "rb") as f:
            while True:
                try:
                    h = pickle.load(f)
                    if h.id == hotel_id:       
                        print("HOTEL ALREADY PRESENT.")
                        found = True
                        break
                except EOFError:
                    break

    if found:
        return     
                    
    name=str(input("Enter name of the Hotel:"))
    address=str(input("Enter address of the Hotel:"))
    hotel=Hotel(hotel_id,name,address)
    with open (HOTELS_FILE,"ab") as f:
        pickle.dump(hotel,f)
    print(f"Hotel with {hotel_id} is added successfully.")
def add_room():
    hotel_id=int(input("Enter Hotel Id:"))
    t=False
    if os.path.exists(HOTELS_FILE):
        with open(HOTELS_FILE, "rb") as f:
            while True:
                try:
                    h = pickle.load(f)
                    if (h.id == hotel_id):       
                        t = True
                        break
                except EOFError:
                    break

    if not t:
        print("HOTEL ID NOT FOUND. ADD HOTEL FIRST.")
        return
    number=int(input("Enter room number:"))
    found=False
    if os.path.exists(ROOMS_FILE):
        with open(ROOMS_FILE, "rb") as f:
            while True:
                try:
                    r = pickle.load(f)
                    if (r.number == number and r.hotel_id == hotel_id):       
                        print("ROOM ALREADY ADDED.")
                        found = True
                        break
                except EOFError:
                    break

    if found:
        return  
    room_type=str(input("Enter room type:"))
    price=float(input("Enter price:"))
    description=str(input("Enter description:"))
    room=Room(hotel_id, number, room_type, price, description)
    with open (ROOMS_FILE,"ab") as f:
        pickle.dump(room,f)
    print(f"Room added successfully.")
def show_hotels():
    if not os.path.exists(HOTELS_FILE):
        print("NO RECORDS FOUND!!")
        return
    with open (HOTELS_FILE,"rb") as f:
        print("\n--- HOTELS ---")
        while True:
            try:
                hotel=pickle.load(f)
                hotel.display()
            except EOFError:
                break
    print()
def show_all_rooms():
    if not os.path.exists(ROOMS_FILE):
        print("NO RECORDS FOUND!!")
        return
    with open (ROOMS_FILE,"rb") as f:
        print("\n--- ROOMS ---")
        while True:
            try:
                ROOM=pickle.load(f)
                ROOM.display()
            except EOFError:
                break
    print()
def show_room_of_particular_hotel(hotel_id):
    found=False
    with open (ROOMS_FILE,"rb") as f:
        while True:
            try:
                room=pickle.load(f)
                if (room.hotel_id==hotel_id):
                    room.display()
                    found=True
            except EOFError:
                break
    if not found:
        print("NO ROOMS FOR THIS HOTEL")
        return
def Book_Room():
    show_hotels()
    hotel_id=int(input("Enter the hotel Id you want:"))
    hotel_found=False
    if os.path.exists(HOTELS_FILE):
        with open(HOTELS_FILE, "rb") as f:
            while True:
                try:
                    h = pickle.load(f)
                    if (h.id == hotel_id):
                        hotel_found = True
                        break
                except EOFError:
                    break

    if not hotel_found:
        print("HOTEL NOT FOUND.")
        return    
    room_found=False
    if os.path.exists(ROOMS_FILE):
        with open(ROOMS_FILE, "rb") as p:
            while True:
                try:
                    i=pickle.load(p)
                    if(i.hotel_id==hotel_id):
                        i.display()
                        room_found=True
                except EOFError:
                    break
    if not room_found:
        print(f"Rooms in hotel ID{hotel_id} not present.")
        return
    room_number=int(input("Enter room number you want to book:"))
    room_type=None
    if os.path.exists(ROOMS_FILE):
        with open(ROOMS_FILE,"rb") as f2:
            while True:
                try:
                    r=pickle.load(f2)
                    if (r.hotel_id==hotel_id and r.number==room_number):
                        room_type=r.room_type
                        break
                except EOFError:
                    break
    if room_type is None:
        print("ROOM NOT FOUND.")
        return
    print("Enter dates in YYYY-MM-DD format.")
    ci=str(input("Enter check in date:"))
    co=str(input("Enter check out date:"))
    c_i=datetime.date.fromisoformat(ci)
    c_o=datetime.date.fromisoformat(co)
    if (c_o<=c_i):
        print("Check out must be after check in.")
        return
    today_ist = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=5, minutes=30))).date()
    if c_i< today_ist:
        print("CHECK-IN IS IN THE PAST.")
        return
    booking_room = f"{hotel_id}-{room_number}"
    if os.path.exists(BOOKINGS_FILE):
        with open(BOOKINGS_FILE, "rb") as f3:
            while True:
                try:
                    b = pickle.load(f3)
                    b_room_str = str(b.room_number)

                    if "-" in b_room_str:
                        try:
                            if b_room_str == booking_room:
                                ex_in = datetime.date.fromisoformat(str(b.check_in_date))
                                ex_out = datetime.date.fromisoformat(str(b.check_out_date))
                                if (c_i < ex_out) and (c_o > ex_in):
                                    print("ROOM IS NOT AVAILABLE FOR THE GIVEN DATES.")
                                    return
                        except Exception:
                            print("FOUND INVALID EXISTING BOOKING FORMAT; CANNOT BOOK.")
                            return

                    else:
                        try:
                            if int(b_room_str) == room_number:
                                ex_in = datetime.date.fromisoformat(str(b.check_in_date))
                                ex_out = datetime.date.fromisoformat(str(b.check_out_date))
                                if (c_i < ex_out) and (c_o > ex_in):
                                    print("ROOM IS NOT AVAILABLE FOR THE GIVEN DATES.")
                                    return
                        except Exception:
                            print("FOUND INVALID EXISTING BOOKING FORMAT; CANNOT BOOK.")
                            return

                except EOFError:
                    break
    booking_id = 1
    if os.path.exists(BOOKINGS_FILE):
        with open(BOOKINGS_FILE, "rb") as f4:
            while True:
                try:
                    bb = pickle.load(f4)
                    try:
                        if int(bb.booking_id) >= booking_id:
                            booking_id = int(bb.booking_id) + 1
                    except Exception:
                        pass
                except EOFError:
                    break
    guest_name = input("Enter Guest Name:")
    guest_number = input("Enter Guest Contact Number:")

    booking_room = f"{hotel_id}-{room_number}"
    booking = Booking(str(booking_id), booking_room, room_type, guest_name, guest_number, c_i.isoformat(), c_o.isoformat())
    with open(BOOKINGS_FILE, "ab") as f5:
        pickle.dump(booking, f5)

    print(f"BOOKING SUCCESSFUL. BOOKING ID = {booking_id}")
def show_booking():
    if not os.path.exists(BOOKINGS_FILE):
        print("NO BOOKINGS FOUND.")
        return
    with open(BOOKINGS_FILE,"rb") as f:
        print("\n--- BOOKINGS ---")
        while True:
            try:
                b=pickle.load(f)
                b.display()
            except EOFError:
                break
    print()
def delete_booking():
    booking_id=int(input("Enter the booking id to delete:"))
    found = False
    if not os.path.exists(BOOKINGS_FILE):
        print("NO FILE FOUND.")
        return
    kept=[]
    with open(BOOKINGS_FILE,"rb") as f:
        while True:
            try:
                booking=pickle.load(f)
                if booking.booking_id==booking_id:
                    kept.append(booking)
                else:
                    found=True
            except EOFError:
                break
    if found:
        with open(BOOKINGS_FILE,"wb") as f2:
            for booking in kept:
                pickle.dump(booking,f2)
        print("Record deleted.")
    else:
        print("Record not found.")

def menu():
    while True:
        print("""
===== MULTI-HOTEL BOOKING MANAGEMENT SYSTEM =====
1. Add Hotel
2. Add Room
3. Show list of Hotels
4. Show all rooms of Hotels
5. Show Rooms of particular Hotel
6. Book Room
7. Show All bookings
8. Delete bookings
9. EXIT
""")
        ch=int(input("Enter your choice(from 1-9):"))
        if (ch==1):
            add_hotel()
        elif (ch==2):
            add_room()
        elif (ch==3):
            show_hotels()    
        elif (ch==4):
            show_all_rooms()
        elif (ch==5):
            hotel_id=int(input("Enter the id of hotel you want to choose:"))
            show_room_of_particular_hotel(hotel_id)
        elif (ch==6):
            Book_Room()
        elif (ch==7):
            show_booking()
        elif (ch==8):
            delete_booking()
        elif (ch==9):
            print("Existing Program....")
            break
        else:
            print("INVALID CHOICE")
if __name__=="__main__":
    menu()


                 
                 
                 
                 
                 
                 
                 
                 
                

        
    
            
    
    
    
    
