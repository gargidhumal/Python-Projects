import sqlite3
from datetime import date

# ==========================
# DATABASE
# ==========================

conn = sqlite3.connect("pet_adoption.db")
cursor = conn.cursor()

# Pet Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS pets(
    pet_id INTEGER PRIMARY KEY,
    pet_name TEXT,
    breed TEXT,
    status TEXT DEFAULT 'Available'
)
""")

# Adopter Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS adopters(
    adopter_id INTEGER PRIMARY KEY,
    adopter_name TEXT,
    phone TEXT
)
""")

# Adoption Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS adoption(
    transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,
    adopter_id INTEGER,
    pet_id INTEGER,
    adoption_date TEXT,
    return_date TEXT,
    status TEXT
)
""")

conn.commit()

# ==========================
# ADD PET
# ==========================

def add_pet():
    pet_id = int(input("Pet ID: "))
    pet_name = input("Pet Name: ")
    breed = input("Breed: ")

    cursor.execute(
        "INSERT INTO pets VALUES(?,?,?,?)",
        (pet_id, pet_name, breed, "Available")
    )

    conn.commit()
    print("Pet Added Successfully.")

# ==========================
# ADD ADOPTER
# ==========================

def add_adopter():
    adopter_id = int(input("Adopter ID: "))
    adopter_name = input("Adopter Name: ")
    phone = input("Phone Number: ")

    cursor.execute(
        "INSERT INTO adopters VALUES(?,?,?)",
        (adopter_id, adopter_name, phone)
    )

    conn.commit()
    print("Adopter Added Successfully.")

# ==========================
# PROCESS ADOPTION
# ==========================

def adopt_pet():

    adopter_id = int(input("Enter Adopter ID: "))
    pet_id = int(input("Enter Pet ID: "))

    cursor.execute(
        "SELECT status FROM pets WHERE pet_id=?",
        (pet_id,)
    )

    pet = cursor.fetchone()

    if pet is None:
        print("Pet Not Found")
        return

    if pet[0] != "Available":
        print("Pet Already Adopted!")
        return

    cursor.execute("""
    INSERT INTO adoption(adopter_id,pet_id,adoption_date,status)
    VALUES(?,?,?,?)
    """, (adopter_id, pet_id, str(date.today()), "Adopted"))

    cursor.execute("""
    UPDATE pets
    SET status='Adopted'
    WHERE pet_id=?
    """, (pet_id,))

    conn.commit()

    print("Pet Adopted Successfully.")

# ==========================
# VIEW HISTORY
# ==========================

def view_history():

    cursor.execute("""
    SELECT * FROM adoption
    """)

    records = cursor.fetchall()

    if records:

        print("\nAdoption History\n")

        for row in records:
            print("--------------------------------")
            print("Transaction ID :", row[0])
            print("Adopter ID     :", row[1])
            print("Pet ID         :", row[2])
            print("Adoption Date  :", row[3])
            print("Return Date    :", row[4])
            print("Status         :", row[5])

    else:
        print("No Records Found.")

# ==========================
# RETURN PET
# ==========================

def return_pet():

    pet_id = int(input("Enter Pet ID: "))

    cursor.execute("""
    SELECT status
    FROM pets
    WHERE pet_id=?
    """, (pet_id,))

    pet = cursor.fetchone()

    if pet is None:
        print("Pet Not Found")
        return

    if pet[0] == "Available":
        print("Pet Already Available")
        return

    cursor.execute("""
    UPDATE pets
    SET status='Available'
    WHERE pet_id=?
    """, (pet_id,))

    cursor.execute("""
    UPDATE adoption
    SET return_date=?,
        status='Returned'
    WHERE pet_id=? AND status='Adopted'
    """, (str(date.today()), pet_id))

    conn.commit()

    print("Pet Returned Successfully.")

# ==========================
# DELETE TRANSACTION
# ==========================

def delete_transaction():

    tid = int(input("Enter Transaction ID: "))

    cursor.execute("""
    DELETE FROM adoption
    WHERE transaction_id=?
    """, (tid,))

    conn.commit()

    print("Transaction Deleted.")

# ==========================
# VIEW PETS
# ==========================

def view_pets():

    cursor.execute("SELECT * FROM pets")

    pets = cursor.fetchall()

    print("\nPet Details\n")

    for pet in pets:
        print(pet)

# ==========================
# MAIN MENU
# ==========================

while True:

    print("\n========== PET ADOPTION MANAGEMENT ==========")
    print("1. Add Pet")
    print("2. Add Adopter")
    print("3. Process Adoption")
    print("4. View Adoption History")
    print("5. Return Pet")
    print("6. Delete Transaction")
    print("7. View Pets")
    print("8. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_pet()

    elif choice == "2":
        add_adopter()

    elif choice == "3":
        adopt_pet()

    elif choice == "4":
        view_history()

    elif choice == "5":
        return_pet()

    elif choice == "6":
        delete_transaction()

    elif choice == "7":
        view_pets()

    elif choice == "8":
        print("Thank You!")
        break

    else:
        print("Invalid Choice.")

conn.close()