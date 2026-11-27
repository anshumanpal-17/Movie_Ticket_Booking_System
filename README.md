
# 🎬 Movie Ticket Booking System

## 📌 Project Overview

The **Movie Ticket Booking System** is a console-based application developed using Python 3. It allows users to book movie tickets, cancel bookings, view seat availability, and manage bookings through a simple menu-driven interface.

The application uses file handling to store booking information permanently in a `bookings.txt` file.

## 🎯 Project Objectives

- Develop a console-based movie ticket booking application.
- Allow users to book and cancel movie tickets.
- Display seat availability using a seat map.
- Prevent duplicate seat bookings.
- Validate seat numbers before booking.
- Store and retrieve booking information using file handling.

## 🛠️ Technologies Used

- **Programming Language:** Python 3
- **Concepts Used:**
  - Lists and Seat Management
  - Functions
  - Conditional Statements
  - Loops
  - File Handling

## 🎟️ System Specifications

| Specification | Details |
|---|---|
| Total Seats | 15 |
| Rows | A, B, C |
| Seat Numbers | 1 to 5 |
| Seat Format | A1 to C5 |
| Ticket Price | ₹200 per seat |
| Storage File | bookings.txt |

## ✨ Features

### 1. Book Tickets
- Select an available seat.
- Enter the passenger's name.
- Calculate the ticket amount automatically.
- Save booking details to a file.

### 2. Cancel Booking
- Cancel an existing booking.
- Make the seat available again.
- Update the booking file.

### 3. Display Seat Map
- View all 15 seats.
- `X` represents a booked seat.
- `_` represents an available seat.

### 4. View Booking Details
- Display all booked seats and passenger names.

### 5. Seat Validation
- Accept only valid seats from A1 to C5.
- Prevent booking an already occupied seat.

### 6. File Handling
- Load previous bookings when the program starts.
- Save booking changes automatically.

## 📂 Project Structure

```text
MOVIE_TICKET_BOOKING_SYSTEM/
│
├── codebase/
│   ├── bookings.txt
│   └── movie_ticket.py
│
├── documentation/
│   ├── MOVIE TICKET BOOKING SYSTEM.pdf
│   └── Movie Ticket Booking System.docx
│
└── README.md
```

## ▶️ How to Run the Project

### Step 1: Install Python

Download and install Python 3:

https://www.python.org/downloads/

### Step 2: Open the Project Folder

Open the `MOVIE_TICKET_BOOKING_SYSTEM` folder in VS Code.

### Step 3: Open the Terminal

In VS Code, select:

**Terminal → New Terminal**

### Step 4: Navigate to the Codebase Folder

```bash
cd codebase
```

### Step 5: Run the Program

```bash
python movie_ticket.py
```

## 📋 Main Menu

The program provides the following menu options:

```text
===================================
     MOVIE TICKET BOOKING SYSTEM
===================================

MENU
1. Book Ticket
2. Cancel Booking
3. Seat Map
4. View Booking Details
5. Exit

Enter your menu option:
```

## 🪑 Sample Seat Map

If seats A1, A2, and A3 are booked, the seat map will look like this:

```text
========== MOVIE SEAT MAP ==========
       1  2  3  4  5
Row A:  X  X  X  _  _
Row B:  _  _  _  _  _
Row C:  _  _  _  _  _

Seats left: 12
====================================
```

## 🧪 Test Cases

| Test Case | Input / Scenario | Expected Output |
|---|---|---|
| Test Case 1 | Book A1 for Aman | Seat A1 booked for Aman. Amount: 200 |
| Test Case 2 | Book the last available seat C5 | Seat C5 booked for Riya. Amount: 200 |
| Test Case 3(a) | Book an already booked seat A1 | Seat A1 is already booked. |
| Test Case 3(b) | Enter invalid seat Z9 | Invalid seat message displayed. |
| Test Case 4 | Book A2 and A3 for Neha | Seats A2, A3 booked for Neha. Amount: 400 |

## 💰 Ticket Pricing

The ticket price is fixed at ₹200 per seat.

**Formula:**

```text
Total Amount = Number of Seats × 200
```

Example:

```text
2 Seats × ₹200 = ₹400
```

## 💾 Data Storage

Booking information is stored in:

`codebase/bookings.txt`

Example:

```text
A1,Aman
A2,Neha
A3,Neha
```

The application loads previously saved bookings when it starts and updates the file whenever a booking is changed.

## 📚 Documentation

The `documentation/` folder contains the project documentation.

- Project report in PDF format.
- Editable project documentation in Word format.

## 🚀 Future Enhancements

- Add movie selection functionality.
- Add show timings.
- Generate booking confirmation receipts.
- Add customer contact information.
- Generate unique booking IDs.
- Develop a graphical user interface (GUI).
- Add admin login functionality.

## 👨‍💻 Project Information

| Detail | Information |
|---|---|
| Project No. | 50 |
| Project Title | Movie Ticket Booking System |
| Language | Python 3 |
| Application Type | Console-Based Application |
| Ticket Price | ₹200 per seat |

## 📄 License

This project is developed for educational and academic purposes.

---

⭐ If you find this project useful, feel free to star the repository!
