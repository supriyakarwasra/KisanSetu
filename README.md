# 🌾 KisanSetu — Smart Farmer Procurement Platform

## 📌 Overview

KisanSetu is a web-based farmer procurement management platform designed to make the agricultural procurement process simple, organized, and transparent.

The application allows farmers to register their details, book procurement slots, check their bookings, view their position in the queue, and track payment information from a single platform.

---

## 🎯 Objectives

The main objectives of KisanSetu are:

- Simplify farmer registration
- Reduce waiting through advance slot booking
- Provide information about available procurement slots
- Allow farmers to view their bookings
- Show the farmer's live queue position
- Provide payment tracking
- Create a simple and farmer-friendly digital platform
- Reduce manual work at procurement centres

---

## ✨ Features

### 1. 👨‍🌾 Farmer Registration

Farmers can register by providing:

- Name
- Mobile number
- Village
- District
- State
- Crop
- Procurement centre

The information is stored in the application's database.

### 2. 📅 Slot Booking

Farmers can select:

- Mobile number
- Crop
- Procurement centre
- Booking date
- Time slot

The application checks whether the selected slot has already been booked.

### 3. 🕐 Available Slots

KisanSetu provides available time slots for a selected procurement centre and date.

Current time slots include:

- 09:00 AM
- 10:00 AM
- 11:00 AM
- 12:00 PM
- 02:00 PM
- 03:00 PM

### 4. 📋 My Bookings

Farmers can enter their mobile number to view their bookings.

They can see:

- Booking ID
- Crop
- Centre
- Date
- Time
- Cancellation option

### 5. ❌ Booking Cancellation

Farmers can cancel an existing booking through the My Bookings section.

### 6. 📊 Live Queue

Farmers can enter their mobile number to check:

- Their booking
- Queue position
- Number of farmers ahead of them

### 7. 💰 Payment Tracking

KisanSetu includes a dedicated Payment Tracking section where farmers can check information related to their procurement payment.

---

## 🖥️ Application Pages

The application contains the following main sections:

KisanSetu
│
├── 🏠 Home
├── 👨‍🌾 Farmer Registration
├── 📅 Slot Booking
├── 📋 My Bookings
├── 📊 Live Queue
├── 💰 Payment Tracking
└── 🕐 Available Slots

---

## 🛠️ Technologies Used

### Frontend

- HTML5
- CSS3
- JavaScript
- Responsive Web Design

### Backend

- Python
- Flask

### Database

- SQLite

### Development Tools

- Visual Studio Code
- Python
- Flask Development Server

---

## 📂 Project Structure

KisanSetu/
│
├── app.py
├── database.db
│
├── templates/
│   ├── index.html
│   ├── register.html
│   ├── booking.html
│   ├── confirmation.html
│   ├── my_bookings.html
│   ├── live_queue.html
│   ├── payment_tracking.html
│   └── cancel_success.html
│
└── README.md

---

## ⚙️ Installation

### Step 1: Install Python

Make sure Python is installed on your computer.

Check the Python version using:

python --version

---

### Step 2: Install Flask

Open the terminal in the KisanSetu project folder and run:

pip install flask

---

### Step 3: Run the Application

Run the following command:

python app.py

The Flask server should start and display something similar to:

* Running on http://127.0.0.1:5000

---

### Step 4: Open the Application

Open your web browser and visit:

http://127.0.0.1:5000

---

## 🗄️ Database

KisanSetu uses SQLite as its database.

The application creates a database named:

database.db

### Farmers Table

The farmers table stores:

- Farmer ID
- Name
- Mobile number
- Village
- District
- State
- Crop
- Procurement centre

### Bookings Table

The bookings table stores:

- Booking ID
- Mobile number
- Crop
- Procurement centre
- Booking date
- Time slot

The booking system prevents the same procurement centre, date, and time slot from being booked more than once.

---

## 🔄 Application Workflow

Farmer
   ↓
Farmer Registration
   ↓
Select Crop
   ↓
Select Procurement Centre
   ↓
Select Date and Time Slot
   ↓
Booking Confirmation
   ↓
Check My Bookings
   ↓
Check Live Queue
   ↓
Visit Procurement Centre
   ↓
Payment Tracking

---

## 🎨 User Interface

KisanSetu uses a modern agriculture-inspired user interface.

The design includes:

- 🌿 Green agricultural theme
- 🟡 Attractive accent colours
- 🧑‍🌾 Farmer-friendly interface
- 📱 Responsive design
- 🃏 Service cards
- ✨ Hover effects and animations
- 📊 Dashboard-style information
- 🔘 Separate Quick Action buttons
- 📋 Easy-to-use forms

---

## 🔐 Data Handling

KisanSetu uses SQLite to store farmer registration and booking information.

Before creating a booking, the application checks the database to ensure that the selected time slot is available.

This helps prevent duplicate bookings.

---

## 🚀 Future Enhancements

The following features can be added in future versions:

- Farmer login and authentication
- OTP-based mobile verification
- GPS-based procurement centre selection
- SMS notifications
- WhatsApp notifications
- Admin dashboard
- Procurement-centre staff login
- Real-time queue updates
- Digital payment integration
- Digital receipts
- Hindi and regional language support
- Cloud database
- Improved security
- Reports and analytics
- Farmer transaction history
- Crop price information
- Notification system

---

## 👥 Target Users

KisanSetu is mainly designed for:

- 👨‍🌾 Farmers
- 🏢 Procurement Centres
- 👨‍💼 Procurement Staff
- 🏛️ Agricultural Administration

---

## 💡 Problem Being Solved

Traditional agricultural procurement processes may involve:

- Long waiting times
- Manual registration
- Uncertainty about available slots
- Crowded procurement centres
- Difficulty checking booking status
- Difficulty knowing queue position
- Difficulty tracking payment information

KisanSetu aims to solve these problems by providing a single digital platform for farmers and procurement-related services.

---

## 🌟 Benefits

### For Farmers

- Saves time
- Reduces unnecessary waiting
- Easy slot booking
- Easy booking cancellation
- Queue position information
- Convenient payment tracking

### For Procurement Centres

- Better crowd management
- Organized slot scheduling
- Reduced manual work
- Easier booking management
- Better record keeping

### For Administration

- Digital records
- Better monitoring
- Improved transparency
- Easier data management
- Potential for analytics and reporting

---

## 📜 License

This project is developed as an academic/project application.

The project can be released under an appropriate open-source license if required.

---

## 🌾 KisanSetu

Register. Book. Queue. Procure. Track.

Making farmer procurement simpler through technology.
