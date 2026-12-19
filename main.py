import tkinter as tk
from tkinter import messagebox
import appointments as appointment_data
import calendar
from service import Service, classic_cuts, designer_looks, special_treatments
from stylist import stylists
from client import Client, clients

# learning and working with pillow to resize images with Tkinter
from PIL import Image, ImageTk, ImageOps



# creating the main window, no info or functionality yet.
root = tk.Tk()
root.title("Honeybliss Salon")
root.geometry("1200x800")
root.configure(bg="#F9F1EF") #might change to a soft cream

#Main window with title and space for login credentials.
title_label = tk.Label(root, text="Honeybliss Salon", font=("palatino", 35, "bold"), bg="#F9F1EF", fg="#885B5B") #might change to brown
title_label.pack(padx=40, pady=(5,10))

login_frame = tk.Frame(root, bg="#FFFDFB", padx=40, pady=35, highlightbackground="#E8C8C8", highlightthickness=1) #might change to cream
login_frame.pack(pady=30)
login_message = tk.Label(login_frame, text="Please log in or create an account to continue.", font=("palatino", 15), bg="#FFFDFB", fg="#D4A5A5") #might change to brown
login_message.pack(pady=5)

#username entry field
username_label = tk.Label(login_frame, text="Username:", font=("palatino", 12), bg="#FFFDFB", fg="#D4A5A5") #might change to brown
username_label.pack(anchor="w", pady=(15, 5))
username_entry = tk.Entry(login_frame, font=("palatino", 12), width=30) #might change to cream
username_entry.pack(pady=5)

#password entry field
password_label = tk.Label(login_frame, text="Password:", font=("palatino", 12), bg="#FFFDFB", fg="#D4A5A5") #might change to brown
password_label.pack(anchor="w", pady=(15, 5))
password_entry = tk.Entry(login_frame, font=("palatino", 12), width=30, show="*") #might change to cream
password_entry.pack(pady=5)

# Login Credentials
def login():
    username = username_entry.get()
    password = password_entry.get()

    if username == "admin" and password == "123":  
        login_frame.pack_forget()  # Hides the login frame
        dashboard_frame.pack(fill="both", expand=True)
    else:
        messagebox.showerror("Login Failed", "Invalid username or password. Please try again.")

#login button
login_button = tk.Button(login_frame, text="Login", command=login, font=("palatino", 12), bg="#D4A5A5", fg="#FFFDFB", width=15, activebackground="#C09090", activeforeground="#FFFDFB", relief="flat", cursor="hand2") #might change to brown
login_button.pack(pady=(20, 5))

create_account_message = tk.Label(login_frame, text="To create an account, please contact the administrator.", font=("palatino", 12), bg="#FFFDFB", fg="#D4A5A5") #might change to brown
create_account_message.pack(pady=(15, 5))
#end of main window and login screen.








#main dashboard window with buttons for each of the main functions of the salon management system.
dashboard_frame = tk.Frame(root, bg="#FFFDFB") #might change to cream

# dashboard side menu with buttons for each of the main functions of the salon management system. Will be available on all pages.
side_menu = tk.Frame(dashboard_frame, bg="#66434A", width=230,bd=1, relief="solid", highlightbackground="#D4A5A5") #might change to cream
side_menu.pack(side="left", fill="y")
side_menu.pack_propagate(False)

content_frame = tk.Frame(dashboard_frame, bg="#FFFDFB")
content_frame.pack(side="right", fill="both", expand=True)

salon_label = tk.Label(side_menu, text="Honeybliss Salon", font=("palatino",24), bg="#D4A5A5", fg="#FFFDFB")
salon_label.pack(pady=15)

#welcome message box for background with new .create 
welcome_box = tk.Canvas(content_frame, bg="#FFFDFB", highlightthickness=0, width=500, height=110)
welcome_box.pack(pady=(30, 5), padx=30, anchor='nw')

#drawing the box
welcome_box.create_rectangle(20, 0, 480, 110, fill="#D4A5A5", outline="#D4A5A5")
welcome_box.create_rectangle(0, 20, 500, 90, fill="#D4A5A5", outline="#D4A5A5")

welcome_box.create_arc(0, 0, 40, 40, start=90, extent=90, style="pieslice", fill="#D4A5A5", outline="")
welcome_box.create_arc(460, 0, 500, 40, start=0, extent=90, style="pieslice", fill="#D4A5A5", outline="")
welcome_box.create_arc(0, 70, 40, 110, start=180, extent=90, style="pieslice", fill="#D4A5A5", outline="")
welcome_box.create_arc(460, 70, 500, 110, start=270, extent=90, style="pieslice", fill="#D4A5A5", outline="")


# welcome back message with todays date near followed by the 'todays' appointment section. The navigation meny is on the left.
welcome_back_message = tk.Label(welcome_box, text="Welcome back!", font=("palatino", 26, "bold"), bg="#D4A5A5", fg="#66434A") #might change to brown
welcome_back_message.pack(pady=(30, 5), padx=30, anchor='nw')

from datetime import datetime
today = datetime.now().strftime("%A, %B %d, %Y")
today_label = tk.Label(welcome_box, text=today, font=("palatino", 18), bg="#D4A5A5", fg="#66434A") #might change to brown
today_label.pack(pady=(0, 20), padx=30, anchor='nw')

appointments_label = tk.Label(content_frame, text="Today's Appointments", font=("palatino",20, "bold"), bg="#FFFDFB", fg="#66434A") #might change to brown
appointments_label.pack(pady=(20, 10), padx=30, anchor='nw')

appointments_box = tk.Frame(content_frame, bg="#FFFDFB", width=600, height=300, highlightbackground="#D4A5A5", highlightthickness=1)
appointments_box.pack(pady=10 , padx=30, anchor='nw')
appointments_box.pack_propagate(False)



# if no appointments are schedule a message will appear.
no_appointments_message = tk.Label(appointments_box, text="No appointments scheduled for today.", font=("calluna", 14), bg="#FFFDFB", fg="#66434A")
no_appointments_message.pack(pady=20, padx=30, anchor='nw')

# to allow new appointments with the days date to be added to the dashboard.
def refresh_dashboard_appointments():
    for widget in appointments_box.winfo_children():
        widget.destroy()

    today = datetime.now().strftime("%Y-%m-%d")
    todays_appointments = sorted(
        [
            appointment
            for appointment in appointment_data.appointments
            if appointment.date == today
        ],
        key=lambda item: item.time,
    )

    if not todays_appointments:
        tk.Label(
            appointments_box,
            text="No appointments scheduled for today.",
            font=("calluna", 14),
            bg="#FFFDFB",
            fg="#66434A",
        ).pack(anchor="nw", padx=30, pady=20)
        return

    for appointment in todays_appointments:
        tk.Label(
            appointments_box,
            text=(
                f"{appointment.time} - "
                f"{appointment.client.get_full_name()} - "
                f"{appointment.service.service_name}"
            ),
            bg="#FFFDFB",
            fg="#66434A",
            font=("Georgia", 11),
        ).pack(anchor="w", padx=10, pady=5)

refresh_dashboard_appointments()

# end of dashboard














# appointmnets page
appointments_page = tk.Frame(content_frame, bg="#FFFDFB")
appointments_page.pack(fill="both", expand=True)

appointments_page_title = tk.Label(appointments_page, text="Appointments", font=("palatino", 26, "bold"), bg="#FFFDFB", fg="#66434A")
appointments_page_title.pack(pady=15, padx=30, anchor='nw')
appointments_line = tk.Frame(appointments_page, bg="#D4A5A5", height=1)
appointments_line.pack(fill="x", padx=30, pady=(0,5))

 # section for adding removing and editing appointments on appointmnet page
appointment_buttons = tk.Frame(appointments_page, bg="#FFFDFB")
appointment_buttons.pack(pady=10, padx=10, anchor='nw')

def add_appointment():
    appointment_window = tk.Toplevel(root)
    appointment_window.title("Add Appointment")
    appointment_window.geometry("450x650")
    appointment_window.configure(bg="#FFFDFB")

    # Window heading
    tk.Label(appointment_window, text="New Appointment", font=("palatino", 22, "bold"), bg="#FFFDFB", fg="#66434A")

    # choice between creating or an existing client
    tk.Label(appointment_window, text="Client", font=("palatino", 12), bg="#FFFDFB", fg="#66434A").pack()

    client_choice = tk.StringVar(value="Select Existing Client")
    tk.OptionMenu(appointment_window, client_choice, "Select Existing Client", "Create New Client").pack()

    client_names = [client.get_full_name() for client in clients]
    existing_client_choice = tk.StringVar(value=client_names[0] if client_names else "")

    existing_client_menu = tk.OptionMenu(appointment_window, existing_client_choice, *client_names)
    existing_client_menu.pack(pady=5)

    # New client fields
    new_client_frame = tk.Frame(appointment_window, bg="#FFFDFB")
    new_client_entries = {}

    for field in ["First Name", "Last Name", "Phone Number", "Email"]:
        tk.Label(new_client_frame, text=field, bg="#FFFDFB", fg="#66434A").pack()
        entry = tk.Entry(new_client_frame)
        entry.pack()
        new_client_entries[field] = entry

    def update_client_options(*args):
        if client_choice.get() == "Create New Client":
            existing_client_menu.pack_forget()
            new_client_frame.pack(pady=5)
        else:
            new_client_frame.pack_forget()
            existing_client_menu.pack(pady=5)

    client_choice.trace_add("write", update_client_options)

    # Choosing a Stylist
    tk.Label(appointment_window, text="Stylist", font=("palatino", 12), bg="#FFFDFB", fg="#66434A").pack(pady=(10, 2))

    stylist_names = [f"{stylist.first_name} {stylist.last_name}" for stylist in stylists]
    stylist_choice = tk.StringVar(value=stylist_names[0] if stylist_names else "")
    tk.OptionMenu(appointment_window, stylist_choice, *stylist_names).pack()

    # SChoosing a service
    tk.Label(appointment_window, text="Service", font=("palatino", 12), bg="#FFFDFB", fg="#66434A").pack(pady=(10, 2))

    all_services = classic_cuts + designer_looks + special_treatments
    service_names = [service.service_name for service in all_services]
    service_choice = tk.StringVar(value=service_names[0] if service_names else "")
    tk.OptionMenu(appointment_window, service_choice, *service_names).pack()

    # CHoosing a date
    tk.Label(appointment_window, text="Date (YYYY-MM-DD)", font=("palatino", 12), bg="#FFFDFB", fg="#66434A").pack(pady=(10, 2))
    date_entry = tk.Entry(appointment_window)
    date_entry.pack()

    # Choosing a time
    tk.Label(appointment_window, text="Time (HH:MM)", font=("palatino", 12), bg="#FFFDFB", fg="#66434A").pack(pady=(10, 2))
    time_entry = tk.Entry(appointment_window)
    time_entry.pack()

    # Save appointment
    def save_appointment():
        appointment_date = date_entry.get().strip()
        appointment_time = time_entry.get().strip()

        if not appointment_date or not appointment_time:
            messagebox.showerror("Missing Information", "Please enter a date and time.")
            return

        if not client_names:
            messagebox.showerror("Missing Information", "Please add a client or create a new client.")
            return

        if client_choice.get() == "Create New Client":
            first_name = new_client_entries["First Name"].get().strip()
            last_name = new_client_entries["Last Name"].get().strip()
            phone = new_client_entries["Phone Number"].get().strip()
            email = new_client_entries["Email"].get().strip()

            if not all([first_name, last_name, phone, email]):
                messagebox.showerror("Missing Information", "Please complete all client fields.")
                return

            selected_client = Client(first_name, last_name, phone, email)
            clients.append(selected_client)
            client_names.append(selected_client.get_full_name())
            display_clients()
        else:
            selected_client = clients[client_names.index(existing_client_choice.get())]

        if not stylist_names:
            messagebox.showerror("Missing Information", "No stylists are available.")
            return

        if not service_names:
            messagebox.showerror("Missing Information", "No services are available.")
            return

        selected_stylist = stylists[stylist_names.index(stylist_choice.get())]
        selected_service = all_services[service_names.index(service_choice.get())]

        appointment_data.schedule_appointment(selected_client,selected_stylist,selected_service,appointment_date,appointment_time)

        messagebox.showinfo("Thank you", "Appointment booked successfully!")
        # to help 
        refresh_calender()
        refresh_dashboard_appointments()
        appointment_window.destroy() 

    # Save button
    tk.Button(appointment_window, text="Save Appointment", font=("Georgia", 12, "bold"), bg="#D4A5A5",fg="#FFFDFB",command=save_appointment ).pack(pady=15)

# editing appointments that are already booked
def edit_appointment():
    if selected_appointment is None:
        messagebox.showwarning("No Selection", "Please click an appointment on the calendar first.")
        return

    appointment = selected_appointment

    edit_window = tk.Toplevel(root)
    edit_window.title("Edit Appointment")
    edit_window.geometry("400x400")
    edit_window.configure(bg="#F9F1EF")

    tk.Label( edit_window,text="Edit Appointment",font=("Georgia", 18, "bold"),bg="#F9F1EF",fg="#66434A")

    tk.Label( edit_window, text=f"Client: {appointment.client.get_full_name()}",font=("Georgia", 11),bg="#F9F1EF" ).pack(pady=5)

    # Stylist
    tk.Label(edit_window, text="Stylist:", bg="#F9F1EF").pack()
    edit_stylist_names = [
        f"{stylist.first_name} {stylist.last_name}"
        for stylist in stylists
    ]
    current_stylist = ( f"{appointment.stylist.first_name} "f"{appointment.stylist.last_name}")
    stylist_choice = tk.StringVar(value=current_stylist)

    tk.OptionMenu( edit_window, stylist_choice, *edit_stylist_names).pack(pady=5)

    # Service
    tk.Label(edit_window, text="Service:", bg="#F9F1EF").pack()
    edit_services = classic_cuts + designer_looks + special_treatments
    edit_service_names = [
        service.service_name for service in edit_services
    ]
    service_choice = tk.StringVar(value=appointment.service.service_name)

    tk.OptionMenu(edit_window, service_choice, *edit_service_names).pack(pady=5)

    # Date
    tk.Label(edit_window, text="Date (YYYY-MM-DD):", bg="#F9F1EF").pack()
    date_entry = tk.Entry(edit_window)
    date_entry.insert(0, appointment.date)
    date_entry.pack(pady=5)

    # Time
    tk.Label(edit_window, text="Time:", bg="#F9F1EF").pack()
    time_entry = tk.Entry(edit_window)
    time_entry.insert(0, appointment.time)
    time_entry.pack(pady=5)

    def save_changes():
        new_date = date_entry.get().strip()
        new_time = time_entry.get().strip()

        if not new_date or not new_time:
            messagebox.showwarning( "Missing Information","Please enter a date and time." )
            return

        try:
            datetime.strptime(new_date, "%Y-%m-%d")
        except ValueError:
            messagebox.showwarning( "Invalid Date","Please use YYYY-MM-DD for the date." )
            return

        selected_stylist = stylists[edit_stylist_names.index(stylist_choice.get())]
        selected_service = edit_services[edit_service_names.index(service_choice.get())]

        appointment.update_appointment( selected_stylist, selected_service,new_date,new_time)

        appointment_data.appointments.sort( key=lambda item: (item.date, item.time))

        refresh_calender()
        refresh_dashboard_appointments()

        messagebox.showinfo("Updated","Appointment updated successfully!")
        edit_window.destroy()

    tk.Button(edit_window,text="Save Changes",command=save_changes,bg="#D8B5B5",fg="black",font=("Georgia", 11)).pack(pady=15)

# deleting booked appointments
def delete_appointment():
    global selected_appointment

    if selected_appointment is None:
        messagebox.showwarning("No Selection", "Please click an appointment on the calendar first.")
        return

    appointment = selected_appointment

    confirm = messagebox.askyesno( "Delete Appointment", f"Are you sure you want to delete the appointment for {appointment.client.get_full_name()}?" )

    if confirm:
        appointment_data.appointments.remove(appointment)
        selected_appointment = None
        refresh_calender()
        refresh_dashboard_appointments()
        messagebox.showinfo("Deleted", "Appointment deleted successfully!")




add_appointment_button = tk.Button(appointment_buttons, text="Add", font=("palatino", 14), bg="#FFFDFB", fg="#66434A", command=add_appointment)
add_appointment_button.pack(side="left", padx=3, pady=0)

edit_appointment_button = tk.Button(appointment_buttons, text="Edit", font=("palatino", 14), bg="#FFFDFB", fg="#66434A",command=edit_appointment)
edit_appointment_button.pack(side="left", padx=3, pady=0)

delete_appointment_button = tk.Button(appointment_buttons, text="Delete", font=("palatino", 14), bg="#FFFDFB", fg="#66434A",command=delete_appointment)
delete_appointment_button.pack(side="left", padx=3, pady=0)




#calender that holds appointments and ability to remove add and edit 
calender_box = tk.Frame(appointments_page, bg="#FFFDFB")
calender_box.pack(pady=0, padx=15, fill="both", expand=False)
current_month = datetime.now().month
current_year = datetime.now().year

calender_header = tk.Label(calender_box, bg="#FFFDFB")
calender_header.pack(fill="x", pady=15)
month_label = tk.Label(calender_box, text=datetime.now().strftime("%B %Y"), font=("palatino", 16, "bold"), bg="#FFFDFB", fg="#66434A")
month_label.pack(pady=(0, 0))

#grid for calender
calendar_grid = tk.Frame(calender_box, bg="#FFFDFB")
calendar_grid.pack(fill="both", expand=True, pady=5, padx=5)

#spacing (fixing spacing issue)
for column in range(7):
    calendar_grid.grid_columnconfigure(column, weight=1)
for row in range(7):
    calendar_grid.grid_rowconfigure(row, weight=1)

#days of the week placeholders
days_of_the_week = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]

def select_date(selected_day):
    print(f"Selected day: {selected_day.strftime('%Y-%m-%d')}")


for column, day in enumerate(days_of_the_week):
    day_label = tk.Label(calendar_grid, text=day, font=("palatino", 14, "bold"), bg="#FFFDFB", fg="#66434A", width=12, pady=10)
    day_label.grid(row=0, column=column, sticky="nsew")

# troubleshooting fix for selecting an appointment to edit/delete
selected_appointment = None
def select_appointment(appointment):
  global selected_appointment 
  selected_appointment = appointment

#getting correct amount of dated boxs
def refresh_calender():
    #winfo used to get everything inside appointment box on dashboard.
    for widget in calendar_grid.winfo_children():
        widget.destroy()

    for column, day in enumerate(days_of_the_week):
        day_label = tk.Label(calendar_grid, text=day, font=("palatino", 14, "bold"), bg="#FFFDFB", fg="#66434A", width=12, pady=10)
        day_label.grid(row=0, column=column, sticky="nsew")

    weeks = calendar.Calendar(firstweekday=calendar.SUNDAY).monthdatescalendar(current_year, current_month)
    for week_number, week in enumerate(weeks):
        for column, day in enumerate(week):
            if day.month == current_month:
                date_box = tk.Frame(calendar_grid, bg="#FFFDFB", relief="solid", bd=1)
                date_box.grid(row=week_number + 1, column=column, sticky="nsew")
                date_label = tk.Label(date_box, text=str(day.day))
                date_label.pack(anchor='nw', pady=8, padx=8)

                for appointment in appointment_data.appointments:
                    if appointment.date == day.strftime("%Y-%m-%d"):
                        appointment_label = tk.Label(date_box, text=f"{appointment.time} - {appointment.client.get_full_name()}", bg="#FFFDFB", fg="#66434A", cursor="hand2")
                        appointment_label.pack(anchor='w', padx=5)
                        appointment_label.bind("<Button-1>", lambda event, appointment=appointment: select_appointment(appointment))
                                               

refresh_calender()
                                 

def show_appointments():
    welcome_box.pack_forget()
    appointments_label.pack_forget()
    appointments_box.pack_forget()
    clients_page.pack_forget()
    services_page.pack_forget()
    stylists_page.pack_forget()

    appointments_page.pack(fill="both", expand=True)


appointments_listbox = tk.Listbox(appointments_page, font=("palatino", 14), bg="#FFFDFB", fg="#8F5963", width=50, height=10, relief="flat", highlightbackground="#D4A5A5", highlightthickness=1)



# end of appointments page












#start of services page
# adding a scrollbar
def make_scrollable_page(parent):
    container = tk.Frame(parent, bg="#FFFDFB")
    canvas = tk.Canvas(container, bg="#FFFDFB", highlightthickness=0)
    scrollbar = tk.Scrollbar(container, orient="vertical", command=canvas.yview)
    scrollable_frame = tk.Frame(canvas, bg="#FFFDFB")

    scrollable_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )

    canvas_window = canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    def resize_scrollable_frame(event):
        canvas.bind("<configure>"), resize_scrollable_frame
    canvas.bind("<Configure>", lambda e: canvas.itemconfig(canvas_window, width=e.width))
    canvas.configure(yscrollcommand=scrollbar.set)
    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    return container, scrollable_frame




services_page, services_content = make_scrollable_page(content_frame)
services_page_title = tk.Label(services_content, text="Our Services", font=("palatino", 18, "bold"), bg="#FFFDFB", fg="#8F5963")
services_page_title.pack(pady=10, padx=30, anchor='nw')

#displaying services
def display_service_type(type_name, service_list):
    type_label = tk.Label(services_content, text=type_name, font=("palatino", 16, "bold"), bg="#FFFDFB", fg="#8F5963")
    type_label.pack(pady=10, padx=30, anchor='w')

    service_boxes = tk.Frame(services_content, bg="#FFFDFB")
    service_boxes.pack(fill="x", pady=10, padx=30)

    service_boxes.grid_columnconfigure(0, weight=1)
    service_boxes.grid_columnconfigure(1, weight=1)

    for index, service in enumerate(service_list):
        service_box = tk.Frame(service_boxes, bg="#FFFDFB", relief="solid", bd=1, padx=10, pady=10)
        service_box.grid(row=index // 2, column=index % 2, sticky="nsew", padx=5, pady=5)

        service_name = tk.Label(service_box, text=f"{service.service_name} - ${service.price:.2f}", font=("palatino", 14), bg="#FFFDFB", fg="#8F5963")
        service_name.pack(anchor='w', pady=(5, 0))

        duration_label = tk.Label(service_box, text=f"Estimated Time: {service.duration} minutes", font=("palatino", 14), bg="#FFFDFB", fg="#8F5963")
        duration_label.pack(anchor='w', pady=(5, 0))

display_service_type("Classic Cuts", classic_cuts)
display_service_type("Designer Looks", designer_looks)
display_service_type("Special Treatments", special_treatments)

def show_services():
    welcome_box.pack_forget()
    appointments_label.pack_forget()
    appointments_box.pack_forget()
    appointments_page.pack_forget()
    clients_page.pack_forget()
    stylists_page.pack_forget()
    services_page.pack_forget()

    services_page.pack(fill="both", expand=True)

#end of services page






#start of stylists page
stylists_page, stylists_content = make_scrollable_page(content_frame)
stylists_page_title = tk.Label(stylists_content, text="Our Stylists", font=("palatino", 25, "bold"), bg="#FFFDFB", fg="#5C4739")
stylists_page_title.pack(pady=20)

#stylists info displayed on cards.
def display_stylist():
    stylist_photos = [
        "stylist 1.png",
        "stylist 2.png",
        "stylist 3.png",
        "stylist 4.png",
        "stylist 5.png",
        "stylist 6.png",
        "stylist 7.png"
    ]

    stylist_cards_frame = tk.Frame(stylists_content, bg="#FFFDFB") 
    stylist_cards_frame.pack(expand=True)

    for index, stylist in enumerate(stylists):
        stylist_box = tk.Frame(stylist_cards_frame, bg="#C5AB9E", relief="flat", bd=0, highlightbackground="#B47E88", highlightthickness=1, width=240, height=300)
        stylist_box.pack_propagate(False)
        stylist_box.grid(row=index // 2, column=index % 2, sticky="nw", padx=15, pady=15)

        # pillow example for resizing photos.
        photo = Image.open(f"photos/{stylist_photos[index]}")
        photo = photo.resize((180, 180))
        photo = ImageTk.PhotoImage(photo)


        stylist_photo = tk.Label(stylist_box, image=photo, bg="#C5AB9E")
        stylist_photo.image = photo
        stylist_photo.pack(fill="x")

        stylist_info = tk.Frame(stylist_box, bg="#C5AB9E", padx=12, pady=10)
        stylist_info.pack(fill="x")

        stylist_name = tk.Label(stylist_info, text=f"{stylist.first_name} {stylist.last_name}", font=("palatino", 14), bg="#C5AB9E", fg="#EEECEC")
        stylist_name.pack(pady=5)

        stylist_specialties = tk.Label(stylist_info, text=f"Specialties: {', '.join(stylist.specialties)}", font=("palatino", 14), bg="#C5AB9E", fg="#EEECEC")
        stylist_specialties.pack(pady=5)    

        stylist_cards_frame.grid_columnconfigure(0, weight=1)
        stylist_cards_frame.grid_columnconfigure(1, weight=1)
        stylists_page.grid_columnconfigure(1, weight=1)
display_stylist()


def show_stylists():
    welcome_box.pack_forget()
    appointments_label.pack_forget()
    appointments_box.pack_forget()
    appointments_page.pack_forget()
    services_page.pack_forget()
    clients_page.pack_forget()

    stylists_page.pack(fill="both", expand=True)






#End of stylists page









#start of clients page
clients_page = tk.Frame(content_frame, bg="#FFFDFB")
clients_page_title = tk.Label(clients_page, text="Our Clients", font=("palatino", 18, "bold"), bg="#FFFDFB", fg="#634B3B")
clients_page_title.pack(pady=10, padx=30, anchor='nw')

# clients info
# also ability to add new cilents created to the client page.
def display_clients():
    for widget in clients_page.winfo_children():
        if widget != clients_page_title:
            widget.destroy()
            #this is only a temporary deletion of the widget

    search_entry = tk.Entry(clients_page, font=("palatino", 14), width=40, bg="#FFFDFB", fg="#8F5963", relief="raised", bd=1)
    search_entry.pack(anchor="w", padx=30, pady=5)
    search_entry.focus_set()


    clients_list = tk.Listbox(clients_page, font=("palatino", 14), width=65, height=15, bg="#FFFDFB", fg="#634B3B", relief="flat", bd=0)
    clients_list.pack(anchor="w", padx=30, pady=5)
                      

    # Search by phone number, email, or name.
    def update_client_list(event=None):
        search_text = search_entry.get().lower()

        clients_list.delete(0, tk.END)

        for client in clients:
            full_name = f"{client.first_name} {client.last_name}"

            if (search_text in full_name.lower()
                or search_text in client.phone_number.lower()
                or search_text in client.email.lower()):
                clients_list.insert(tk.END, f'{full_name} - {client.phone_number} - {client.email}')

    search_entry.bind("<KeyRelease>", update_client_list)
    update_client_list()


display_clients()




def show_clients():
    welcome_box.pack_forget()
    appointments_label.pack_forget()
    appointments_box.pack_forget()
    appointments_page.pack_forget()
    services_page.pack_forget()
    stylists_page.pack_forget()

    clients_page.pack(fill="both", expand=True)
#end of clients page






def show_dashboard():
    appointments_page.pack_forget()
    clients_page.pack_forget()
    services_page.pack_forget()
    stylists_page.pack_forget()

    welcome_box.pack(pady=30)
    appointments_label.pack()
    appointments_box.pack()

    dashboard_frame.pack(fill="both", expand=True)
# navigation buttons for the dashboard side menu
dashboard_button = tk.Button(side_menu, text="Dashboard", font=("palatino", 20), bg="#D4A5A5", fg="#FFFDFB", width=20, relief="raised",anchor="w", command=show_dashboard)
dashboard_button.pack(pady=10, padx=15)

appointments_button = tk.Button(side_menu, text="Appointments", font=("palatino", 20), bg="#D4A5A5", fg="#FFFDFB", width=20, relief="raised", anchor="w", command=show_appointments)
appointments_button.pack(pady=10, padx=15)

clients_button = tk.Button(side_menu, text="Clients", font=("palatino", 20), bg="#D4A5A5", fg="#FFFDFB", width=20, relief="raised", anchor="w", command=show_clients)
clients_button.pack(pady=10, padx=15)

services_button = tk.Button(side_menu, text="Services", font=("palatino", 20), bg="#D4A5A5", fg="#FFFDFB", width=20, relief="raised",anchor="w", command=show_services)
services_button.pack(pady=10, padx=15)

stylists_button = tk.Button(side_menu, text="Stylists", font=("palatino", 20), bg="#D4A5A5", fg="#FFFDFB", width=20, relief="raised", anchor="w", command=show_stylists)
stylists_button.pack(pady=10, padx=15)











root.mainloop()