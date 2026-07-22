import sqlite3

# ---------------- DATABASE CONNECTION ----------------

conn = sqlite3.connect("payment.db")
cursor = conn.cursor()

# ---------------- CREATE TABLE ----------------

cursor.execute("""
CREATE TABLE IF NOT EXISTS payments(
    payment_id INTEGER PRIMARY KEY,
    passenger_name TEXT,
    booking_id TEXT,
    amount REAL,
    payment_method TEXT,
    payment_status TEXT
)
""")

conn.commit()

# =====================================================
#               5.1 MAKE PAYMENT
# =====================================================

def make_payment():

    print("\n------ MAKE PAYMENT ------")
    print("1. UPI")
    print("2. Credit/Debit Card")
    print("3. Net Banking")

    choice = input("Select Payment Method: ")

    if choice == "1":
        method = "UPI"

    elif choice == "2":
        method = "Credit/Debit Card"

    elif choice == "3":
        method = "Net Banking"

    else:
        print("Invalid Choice")
        return

    payment_id = int(input("Enter Payment ID : "))
    passenger = input("Enter Passenger Name : ")
    booking = input("Enter Booking ID : ")
    amount = float(input("Enter Amount : "))

    status = "Success"

    cursor.execute("""
    INSERT INTO payments
    VALUES(?,?,?,?,?,?)
    """,(payment_id,passenger,booking,amount,method,status))

    conn.commit()

    print("\nPayment Successful!")

# =====================================================
#            5.2 PAYMENT HISTORY
# =====================================================

def view_all_payments():

    cursor.execute("SELECT * FROM payments")

    rows = cursor.fetchall()

    if rows:

        print("\n------ PAYMENT HISTORY ------")

        for row in rows:

            print("---------------------------")
            print("Payment ID :",row[0])
            print("Passenger  :",row[1])
            print("Booking ID :",row[2])
            print("Amount     :",row[3])
            print("Method     :",row[4])
            print("Status     :",row[5])

    else:

        print("No Payment History Found.")

# -----------------------------------------------------

def search_payment_id():

    pid = int(input("Enter Payment ID : "))

    cursor.execute(
        "SELECT * FROM payments WHERE payment_id=?",
        (pid,)
    )

    row = cursor.fetchone()

    if row:

        print("\nPayment Found")
        print(row)

    else:

        print("Payment Not Found")

# -----------------------------------------------------

def search_booking_id():

    booking = input("Enter Booking ID : ")

    cursor.execute(
        "SELECT * FROM payments WHERE booking_id=?",
        (booking,)
    )

    rows = cursor.fetchall()

    if rows:

        for row in rows:

            print("-----------------------")
            print("Payment ID :",row[0])
            print("Passenger  :",row[1])
            print("Booking ID :",row[2])
            print("Amount     :",row[3])
            print("Method     :",row[4])
            print("Status     :",row[5])

    else:

        print("Booking ID Not Found")

# =====================================================
#        5.3 GENERATE TICKET / RECEIPT
# =====================================================

def generate_ticket():

    booking = input("Enter Booking ID : ")

    cursor.execute(
        "SELECT * FROM payments WHERE booking_id=?",
        (booking,)
    )

    row = cursor.fetchone()

    if row:

        print("\n========== AIRLINE TICKET ==========")
        print("Passenger Name :",row[1])
        print("Booking ID     :",row[2])
        print("Amount Paid    :",row[3])
        print("Payment Method :",row[4])
        print("Payment Status :",row[5])
        print("====================================")

    else:

        print("Booking Not Found.")

# -----------------------------------------------------

def generate_receipt():

    pid = int(input("Enter Payment ID : "))

    cursor.execute(
        "SELECT * FROM payments WHERE payment_id=?",
        (pid,)
    )

    row = cursor.fetchone()

    if row:

        print("\n========== PAYMENT RECEIPT ==========")
        print("Receipt No      :",row[0])
        print("Passenger Name  :",row[1])
        print("Booking ID      :",row[2])
        print("Amount Paid     :",row[3])
        print("Payment Method  :",row[4])
        print("Status          :",row[5])
        print("====================================")

    else:

        print("Receipt Not Found.")

# -----------------------------------------------------

def print_ticket():

    booking = input("Enter Booking ID : ")

    cursor.execute(
        "SELECT * FROM payments WHERE booking_id=?",
        (booking,)
    )

    row = cursor.fetchone()

    if row:

        print("\nPrinting Ticket...\n")

        print("******** AIRLINE TICKET ********")
        print("Passenger :",row[1])
        print("Booking ID:",row[2])
        print("Amount    :",row[3])
        print("Method    :",row[4])
        print("Status    :",row[5])
        print("********************************")

    else:

        print("Booking Not Found.")

# =====================================================
#                     MAIN MENU
# =====================================================

while True:

    print("\n========== PAYMENT MANAGEMENT ==========")

    print("1. Make Payment")
    print("2. View All Payments")
    print("3. Search by Payment ID")
    print("4. Search by Booking ID")
    print("5. Generate Ticket")
    print("6. Generate Receipt")
    print("7. Print Ticket")
    print("8. Exit")

    choice = input("Enter Choice : ")

    if choice == "1":
        make_payment()

    elif choice == "2":
        view_all_payments()

    elif choice == "3":
        search_payment_id()

    elif choice == "4":
        search_booking_id()

    elif choice == "5":
        generate_ticket()

    elif choice == "6":
        generate_receipt()

    elif choice == "7":
        print_ticket()

    elif choice == "8":
        print("Thank You!")
        break

    else:
        print("Invalid Choice")

conn.close()