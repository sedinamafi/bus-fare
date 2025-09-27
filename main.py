class Vehicle:
    def __init__(self, name, mileage, capacity):
        self.name = name
        self.mileage = mileage
        self.capacity = capacity

    def fare(self):
        """Calculates the default fare for a vehicle."""
        return self.capacity * 100

class Bus(Vehicle):
    def fare(self):
        """Overrides the fare method to include a maintenance charge for buses."""
        base_fare = super().fare()
        maintenance_charge = base_fare * 0.10
        total_fare = base_fare + maintenance_charge
        return total_fare

school_bus = Bus("School Volvo", 12, 50)
print("Total Bus fare is:", school_bus.fare())