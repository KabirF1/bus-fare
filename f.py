class Vehicle:
    def __init__(self, name, seating_capacity):
        self.name = name
        self.seating_capacity = seating_capacity
       

    def fare(self):
        return self.seating_capacity*100


class Bus(Vehicle):
    def fare(self):
        total_fare = super().fare()
        final_fare = total_fare + (0.10*total_fare)
        return final_fare


bus1 = Bus("Volvo",50)
print("Total Bus fare is: INR",bus1.fare())