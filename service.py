# Service class to represent different salon services offered.
import stylist


class Service:
    def __init__(self, service_name, service_type, price, duration):
        self.service_name = service_name
        self.service_type = service_type
        self.price = price
        self.duration = duration


#3 service types,  first one is "classic cuts"
classic_cuts = [
    Service("Women's Haircut", "Classic Cuts", 50.00, 60),
    Service("Men's Haircut", "Classic Cuts", 50.00, 60),
    Service("Children's Haircut", "Classic Cuts", 30.00, 45),
    Service("Beard Trim", "Classic Cuts", 20.00, 30)
]

#service 2, designer looks
designer_looks = [
    Service("Full Color", "Designer Looks", 130.00 , 120),
    Service("Highlights", "Designer Looks", 100.00, 90),
    Service("Balayage", "Designer Looks", 120.00, 100),
    Service("Ombre", "Designer Looks", 110.00, 90),
    Service("Blowout", "Designer Looks", 80.00, 60)
]

# service 3, special treatments
special_treatments = [
    Service("Deep Conditioning", "Special Treatments", 90.00, 75),
    Service("Keratin Treatment", "Special Treatments", 200.00, 150),
    Service("Scalp Treatment", "Special Treatments", 100.00, 60),
    Service("Hair Mask", "Special Treatments", 80.00, 60),
    Service("Scalp Treatment", "Special Treatments", 100.00, 60),
    Service("Hair Repair", "Special Treatments", 150.00, 120)
]

def show_service_details(self):
    print(f'Service Name: {self.service_name}\nPrice: ${self.price:.2f}\nEstimated Duration: {self.duration} minutes')

