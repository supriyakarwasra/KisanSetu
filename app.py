from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)


# =========================================================
# DATABASE CONNECTION
# =========================================================

def get_db_connection():

    conn = sqlite3.connect("database.db")

    conn.row_factory = sqlite3.Row

    return conn


# =========================================================
# CREATE DATABASE
# =========================================================

def create_database():

    conn = sqlite3.connect("database.db")

    cursor = conn.cursor()


    # -----------------------------------------------------
    # Farmer Table
    # -----------------------------------------------------

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS farmers (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            name TEXT NOT NULL,

            mobile TEXT NOT NULL,

            village TEXT NOT NULL,

            district TEXT NOT NULL,

            state TEXT NOT NULL,

            crop TEXT NOT NULL,

            centre TEXT NOT NULL

        )
    """)


    # -----------------------------------------------------
    # Booking Table
    # -----------------------------------------------------

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS bookings (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            mobile TEXT NOT NULL,

            crop TEXT NOT NULL,

            centre TEXT NOT NULL,

            booking_date TEXT NOT NULL,

            time_slot TEXT NOT NULL,

            payment_status TEXT DEFAULT 'Pending',

            payment_amount REAL DEFAULT 0,

            UNIQUE(centre, booking_date, time_slot)

        )
    """)


    conn.commit()

    conn.close()


# =========================================================
# HOME PAGE
# =========================================================

@app.route("/")
def home():

    return render_template("index.html")


# =========================================================
# FARMER REGISTRATION
# =========================================================

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form["name"]

        mobile = request.form["mobile"]

        village = request.form["village"]

        district = request.form["district"]

        state = request.form["state"]

        crop = request.form["crop"]

        centre = request.form["centre"]


        conn = get_db_connection()


        conn.execute("""
            INSERT INTO farmers
            (
                name,
                mobile,
                village,
                district,
                state,
                crop,
                centre
            )

            VALUES (?, ?, ?, ?, ?, ?, ?)

        """, (
            name,
            mobile,
            village,
            district,
            state,
            crop,
            centre
        ))


        conn.commit()

        conn.close()


        return """
            <h2>🌾 Farmer Registration Successful!</h2>

            <p>Your farmer details have been registered successfully.</p>

            <br>

            <a href="/">Back to Home</a>
        """


    return render_template("register.html")


# =========================================================
# SLOT BOOKING
# =========================================================

@app.route("/booking", methods=["GET", "POST"])
def booking():

    if request.method == "POST":

        mobile = request.form["mobile"]

        crop = request.form["crop"]

        centre = request.form["centre"]

        booking_date = request.form["booking_date"]

        time_slot = request.form["time_slot"]


        conn = get_db_connection()


        # -------------------------------------------------
        # Check whether slot is already booked
        # -------------------------------------------------

        existing_booking = conn.execute("""

            SELECT id

            FROM bookings

            WHERE centre = ?

            AND booking_date = ?

            AND time_slot = ?

        """, (
            centre,
            booking_date,
            time_slot
        )).fetchone()


        if existing_booking:

            conn.close()


            return """

                <h2>❌ Slot Already Booked</h2>

                <p>
                    This time slot is already booked.
                    Please select another slot.
                </p>

                <br>

                <a href="/booking">
                    Go Back to Booking
                </a>

            """


        # -------------------------------------------------
        # Save booking
        # -------------------------------------------------

        cursor = conn.execute("""

            INSERT INTO bookings

            (
                mobile,
                crop,
                centre,
                booking_date,
                time_slot,
                payment_status,
                payment_amount
            )

            VALUES (?, ?, ?, ?, ?, ?, ?)

        """, (
            mobile,
            crop,
            centre,
            booking_date,
            time_slot,
            "Pending",
            0
        ))


        booking_id = cursor.lastrowid


        conn.commit()

        conn.close()


        return render_template(

            "confirmation.html",

            booking_id=booking_id,

            mobile=mobile,

            crop=crop,

            centre=centre,

            booking_date=booking_date,

            time_slot=time_slot

        )


    return render_template("booking.html")


# =========================================================
# CHECK AVAILABLE SLOTS
# =========================================================

@app.route("/available_slots")
def available_slots():

    centre = request.args.get("centre")

    booking_date = request.args.get("booking_date")


    if not centre or not booking_date:

        return {
            "error":
            "Centre and booking date are required"
        }


    all_slots = [

        "09:00 AM",

        "10:00 AM",

        "11:00 AM",

        "12:00 PM",

        "02:00 PM",

        "03:00 PM"

    ]


    conn = get_db_connection()


    booked_slots = conn.execute("""

        SELECT time_slot

        FROM bookings

        WHERE centre = ?

        AND booking_date = ?

    """, (
        centre,
        booking_date
    )).fetchall()


    conn.close()


    booked = []


    for row in booked_slots:

        booked.append(row["time_slot"])


    slot_status = []


    for slot in all_slots:

        if slot in booked:

            slot_status.append({

                "time": slot,

                "available": False

            })

        else:

            slot_status.append({

                "time": slot,

                "available": True

            })


    return slot_status


# =========================================================
# MY BOOKINGS
# =========================================================

@app.route("/my_bookings", methods=["GET", "POST"])
def my_bookings():

    bookings = []

    mobile = ""


    if request.method == "POST":

        mobile = request.form["mobile"]


        conn = get_db_connection()


        bookings = conn.execute("""

            SELECT *

            FROM bookings

            WHERE mobile = ?

            ORDER BY booking_date, time_slot

        """, (
            mobile,
        )).fetchall()


        conn.close()


    return render_template(

        "my_bookings.html",

        bookings=bookings,

        mobile=mobile

    )


# =========================================================
# CANCEL BOOKING
# =========================================================

@app.route(
    "/cancel_booking/<int:booking_id>",
    methods=["POST"]
)
def cancel_booking(booking_id):

    conn = get_db_connection()


    # -----------------------------------------------------
    # Check booking
    # -----------------------------------------------------

    booking = conn.execute("""

        SELECT *

        FROM bookings

        WHERE id = ?

    """, (
        booking_id,
    )).fetchone()


    if not booking:

        conn.close()


        return """

            <h2>❌ Booking Not Found</h2>

            <br>

            <a href="/my_bookings">
                Back to My Bookings
            </a>

        """


    # -----------------------------------------------------
    # Delete booking
    # -----------------------------------------------------

    conn.execute("""

        DELETE FROM bookings

        WHERE id = ?

    """, (
        booking_id,
    ))


    conn.commit()

    conn.close()


    return render_template(
        "cancel_success.html"
    )


# =========================================================
# LIVE QUEUE
# =========================================================

@app.route("/live_queue", methods=["GET", "POST"])
def live_queue():

    booking = None

    queue_position = None

    farmers_ahead = None

    mobile = ""


    if request.method == "POST":

        mobile = request.form["mobile"]


        conn = get_db_connection()


        # -------------------------------------------------
        # Find farmer's booking
        # -------------------------------------------------

        booking = conn.execute("""

            SELECT *

            FROM bookings

            WHERE mobile = ?

            ORDER BY booking_date, time_slot

            LIMIT 1

        """, (
            mobile,
        )).fetchone()


        if booking:

            # ---------------------------------------------
            # Count farmers before this booking
            # ---------------------------------------------

            queue_position = conn.execute("""

                SELECT COUNT(*)

                FROM bookings

                WHERE centre = ?

                AND booking_date = ?

                AND id <= ?

            """, (

                booking["centre"],

                booking["booking_date"],

                booking["id"]

            )).fetchone()[0]


            farmers_ahead = queue_position - 1


        conn.close()


    return render_template(

        "live_queue.html",

        booking=booking,

        queue_position=queue_position,

        farmers_ahead=farmers_ahead,

        mobile=mobile

    )


# =========================================================
# PAYMENT TRACKING
# =========================================================

@app.route(
    "/payment_tracking",
    methods=["GET", "POST"]
)
def payment_tracking():

    payment = None

    mobile = ""


    if request.method == "POST":

        mobile = request.form["mobile"]


        conn = get_db_connection()


        # -------------------------------------------------
        # Find latest booking of farmer
        # -------------------------------------------------

        payment = conn.execute("""

            SELECT *

            FROM bookings

            WHERE mobile = ?

            ORDER BY booking_date DESC, id DESC

            LIMIT 1

        """, (
            mobile,
        )).fetchone()


        conn.close()


    return render_template(

        "payment_tracking.html",

        payment=payment,

        mobile=mobile

    )


# =========================================================
# RUN APPLICATION
# =========================================================

if __name__ == "__main__":

    create_database()

    app.run(debug=True)