class BusFare:
    def __init__(self,base_fare,per_km_rate):
        self.base_fare=base_fare
        self.per_km_rate=per_km_rate

    def calculate_fare(self,distance):
        return self.base_fare+(self.per_km_rate*distance)
    
# Example usage
fare=BusFare(base_fare=10, per_km_rate=2)
print("Fare for 5km:", fare.calculate_fare(5))
print("fare for 12km:", fare.calculate_fare(12))