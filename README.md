# SDEV_220_Final_Project_Emma_Jackson

# Honeybliss Salon
Honeybliss Salon is a high end local owned salon in New York City. They are commited to providing friendly, efficient, and excelent care for you are your hair needs.

## Description

Honeybliss Salon is a user-friendly salon management application designed to help salon staff organize daily operations. It allows users to manage client information, view stylists and their specialties, browse salon services, and schedule, edit, and delete appointments. 

## Requirements

- Python 3.10 or newer
- Pillow (PIL) for loading and displaying client and stylists information. 
- Tkinter

## Setup
1. Download or clone the Honeybliss Salon repository from GitHub.
2. Open visual studio code
3. Select file then open folder and open the Honeybliss_salon project folder
4. On the left panel, locate and open README.md to view the project instructions
5. Open the terminal by selecting terminal then new terminal
6. Create a virtual environment: python -m venv .venv
7. Activate virtual environment: .\.venv/Scripts/activate
8. Install pillow, you will loose information without it: python -m pip install Pillow


## How to run
1. Open the terminal in Visual Studio Code
2. Ensure your virtual environment is activated as per the previous instructions.
3. With the terminal still open, navigate to the Honeybliss Salon folder using command: cd Honeybliss_salon
4. Run the application by typing into the terminal: python main.py
5. You should now see a Honeybliss Salon login window.
 
## How to use

1. Now that you are onto the login page, you will use a username and password to login. USERNAME: admin, PASSWORD: 123
2. click login
3. You should now be looking at a dashboard screen with a welcome message, today's date, and an appointment list for today's clients. 
4. Click the 'Appointments' tab in the left navigation menu, you should be brought to a calendar.
5. Click the 'Add" button in the top left corner.
6. A pop-up appears and we will add a new client.
7. CREATING/ADDING A CLIENT: Under "Client" select "create new client"
    a. Select a stylist
    b. Select a service
    c. Add today's date(it is best to use today's date to test out all functions)
    d. Add a time, "2:30"
    e. At the bottom, please enter in a first name "Thomas", last name "Jefferson", phone number "123-456-7890", and email "thomasjeff@example.com".
    f. Click Save appointment, you will get a confirmation message and once you hit OK, you will see your appointment added to the calendar.
8. Click back to the dashboard, you will see Thomas Jeffersons appointment for today added.
9. Click clients, at the bottom you should see your client added. 
10. EDITING AN APPOINTMENT: Click back on appointments on the left navigation.
    a. Click " TIME - Thomas Jefferson" in the calendar. (nothing will happen yet)
    b. Now, click "Edit" in the left hand corner
    c. You can change the stylist, service type, date, and time. Select "Time:" and change the time.
    d. A confirmation message appears and you can see on the calendar that the appointment is updated. 
    e. Return to the dashboard and you will see the appointment time is changed.
11. DELETING AN APPOINTMENT: Click back to appointments.
    a. Like before, click "Thomas Jefferson", then click "Delete" in the left hand corner.
    b. A confirmation message will pop up, select "yes".
    c. A success message will come up.
    d. Click back on "DashBoard", you will now see that you have no more appointments. 
12. SEARCHING FOR A CLIENT: Click on :clients" in the left navigation menu.
    a. under "clients" select the "search" box
    b. Search for "Thomas Jefferson", he should still be a new client.
13. Click Services on the left navigation menu, you should be able to scroll through the different kinds of services. 
14.  Click "Stylists" on the left navigation menu, you can scroll through.

## Project structure

Honeybliss_salon/
├── photos/
    └──stylist 1.png
         stylist 2.png
         stylist 3.png
         stylist 4.png
        stylist 5.png
        stylist 6.png
        stylist 7.png
├── appointments.py
├── client.py
├── main.py
├── README.md
├──service.py
├──stylist.py
```


## Student information

- Name: Emma Jackson
- Course: SDEV 220
- Date:12/18/2026
````
