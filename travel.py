def type1(type):
    if type==1:
        return "Bike"
    elif type==2:
        return "Car"
    elif type==3:
        return "Bus"

def vehicle(veh,dist):
    if veh=="Bike":
        if 0<dist<=50:
            rs=5
        elif 50<dist<=200:
            rs=4
        elif dist>200:
            rs=3.5
        return rs
    elif veh=="Car":
        if 0<dist<=50:
            rs=10
        elif 50<dist<=200:
            rs=9
        elif dist>200:
            rs=8
        return rs
    elif veh=="Bus":
        if 0<dist<=50:
            rs=8
        elif 50<dist<=200:
            rs=7
        elif dist>200:
            rs=6
        return rs


def desc(cost):
    return cost*0.05


repeat=True
while repeat:
    try:
        name=input("Enter Passenger Name\t")
        dist=float(input("Enter Distance (km)\t"))
        if dist<=0:
            print("Distance can't be negative or zero")
            continue

        type=int(input("Enter Vehicle Type (1 for Bike, 2 for Car, 3 for Bus)\n\n"))
        if type!=1 or type!=2 or type!=2:
            print("Enter the currect vehicle type\t\n\n")
            continue

        print("Passenger Name\t",name)
        print("Vehicle Type\t",type1(type))
        print("Distance\t",dist," km")
        rate=dist*vehicle(type1(type),dist)
        print("Base Fare\t",rate)
        if rate>1500:
            print("Discount (5%)\t",desc(rate))
            print(f"Total Amount Payable ₹{rate-desc(rate)}")
        else:
            print(f"Total Amount Payable ₹{rate}\t")
        if (dist>500):
            print("Suggestion: It's better to travel by train or flight for long distances.\t")
    
    except ValueError:
        print("Provide Currect Values")
    
    to_continue=input("Enter 'yes' for repeate the program and enter another character to exit\t").lower()
    if to_continue!="yes":
        print("EXITING THE PROGRAM!!!!")
        break