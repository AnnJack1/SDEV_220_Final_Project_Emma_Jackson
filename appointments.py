from client import Client
from stylist import Stylist
from service import Service

# appointment class with attributes for stylist, service, date, and time of the appointment.
class appointment:
    def __init__(self, client, stylist, service, date, time):
        self.client = client
        self.stylist = stylist
        self.service = service
        self.date = date
        self.time = time



# method to display the full appointment details when needed.
    def show_appointment_details(self):
        print(f"Appointment Details:\nClient: {self.client.get_full_name()}\nStylist: {self.stylist.first_name} {self.stylist.last_name}\nService: {self.service.service_name}\nAmount Due: ${self.service.price:.2f}\nDuration: {self.service.duration} minutes\nDate: {self.date}\nTime: {self.time}")

# method to update the stylist, service, date, and time of the appointment when needed.
    def update_appointment(self, stylist, service, date, time):
        self.stylist = stylist
        self.service = service
        self.date = date
        self.time = time

# for cancel method, i want to be able to remove the appointment from the list of appointments when needed. I will create a list of appointments and a method to cancel an appointment by removing it from the list and double checking that they wish to delete
def cancel_appointment(appointment):
    if appointment not in appointments:
        print("Appointment not found.")
        return
    print(f"Are you sure you want to cancel the appointment for {appointment.client.get_full_name()} with {appointment.stylist.first_name} {appointment.stylist.last_name} on {appointment.date} at {appointment.time}?")

    response = input("Enter Y to confirm or N to cancel: ").lower()

    if response == 'y':
        appointments.remove(appointment)
        print("Appointment successfully deleted.")
    else:
        return


# list of all appointments scheduled, stored by earliest date and time first.
appointments = []
  
# addding an appointment to the list of appointments.
def schedule_appointment(client, stylist, service, date, time):
    new_appointment = appointment(client, stylist, service, date, time)
    appointments.append(new_appointment)
    
# sorting the list of appointments by the earliest date and time.
    appointments.sort(key=lambda appointment: (appointment.date, appointment.time))

#confirmation message for when an appointment is scheduled, displaying the client name, stylist name, date, time, and service.
    print(f"Appointment scheduled for {client.get_full_name()} with {stylist.first_name} {stylist.last_name} on {date} at {time} for {service.service_name}.")
    return new_appointment

# method to view appointments scheduled, sorted by earliest date and time first by appointments.sort.
def view_appointments():
    if not appointments:
        print("No appointments scheduled.")
        return
    for appointment in appointments:
        appointment.show_appointment_details()
        print("----------------------------------------")




















