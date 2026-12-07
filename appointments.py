from client import Client
# appointment class with attributes for stylist, service, date, and time of the appointment.
class appointment:
    def __init__(self, client, stylist, date, time, service="Unknown"):
        self.client = client
        self.stylist = stylist
        self.service = service
        self.date = date
        self.time = time
# method to display the full appointment details when needed.
    def show_appointment_details(self):
        print(f"Appointment Details:\nClient: {self.client.get_full_name()}\nStylist: {self.stylist}\nService: {self.service}\nDate: {self.date}\nTime: {self.time}")
# method to update the stylist, service, date, and time of the appointment when needed.
    def update_appointment(self, stylist, service, date, time):
        self.stylist = stylist
        self.service = service
        self.date = date
        self.time = time


# for cancel method, i want to be able to remove the appointment from the list of appointments when needed. I will create a list of appointments and a method to cancel an appointment by removing it from the list and double checking that they wish to delete



# list of all appointments scheduled, stored by earliest date and time first.
appointments = []
# addding an appointment to the list of appointments.
def schedule_appointment(client, stylist, date, time, service="Unknown"):
    new_appointment = appointment(client, stylist, date, time, service)
    appointments.append(new_appointment)
    
# sorting the list of appointments by the earliest date and time.
    appointments.sort(key=lambda appointment: (appointment.date, appointment.time))

#confirmation message
    print(f"Appointment scheduled for {client.get_full_name()} with {stylist} on {date} at {time} for {service}.")
    return appointment

# method to view appointments scheduled, sorted by earliest date and time first by appointments.sort.
def view_appointments():
    if not appointments:
        print("No appointments scheduled.")
        return
    for appointment in appointments:
        appointment.show_appointment_details()
        print("----------------------------------------")


























