# client class with first name, last name, phone number, and email attributes.
class Client():
    def __init__(self, first_name, last_name, phone_number, email):
        self.first_name = first_name
        self.last_name = last_name
        self.phone_number = phone_number
        self.email = email
# method to return the full name of the client when needed.
    def get_full_name(self):
        return f"{self.first_name} {self.last_name}"
    
# method to display the full client details when needed.
    def show_client_details(self):
        print(f"Client Details:\nFirst Name: {self.first_name}\nLast Name: {self.last_name}\nPhone Number: {self.phone_number}\nEmail: {self.email}")

# method to update the phone number and email of the client when needed.
    def update_info(self, phone_number, email):
        self.phone_number = phone_number
        self.email = email


# client list
clients = []

# adding a client
def add_client(first_name, last_name, phone_number, email):
    client = Client(first_name, last_name, phone_number, email)
    clients.append(client)


# viewing all clients in alphabetical order with last name listed first then first name.
def view_clients(clients):
    sorted_clients = sorted(clients, key=lambda client: (client.last_name, client.first_name))
    for client in sorted_clients:
        print(f"{client.last_name}, {client.first_name}: {client.phone_number}, {client.email}")


# registred client list
clients = [
    Client("Marty", "Spawn", "123-456-7890", "marty.sp@example.com"),
    Client("Alex", "Smith", "987-654-3210", "alex.smith@example.com"),
    Client("Justin", "Davis", "555-123-4567", "justin.davis@example.com"),
    Client("Emily", "Johnson", "555-987-6543", "emily.johnson@example.com"),
    Client("Chris", "Brown", "555-456-7890", "chris.brown@example.com"),
]