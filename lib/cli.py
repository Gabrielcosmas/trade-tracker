from lib.db.models import Student, Trade

def menu():
    print("\nWelcome to Trade Tracker")
    print("STUDENTS")
    print("1. Create student")
    print("2. View all students")
    print("3. Find student by ID")
    print("4. Delete student")
    print("5. View student's trades")
    print("TRADES")
    print("6. Create trade")
    print("7. View all trades")
    print("8. Find trade by ID")
    print("9. Delete trade")
    print("0. Exit")

def main():
    while True:
        menu()
        choice = input("> ")
        if choice == "0":
            print("Goodbye!")
            break
        elif choice == "1":
            name = input("Student name: ")
            email = input("Student email: ")
            student = Student.create(name, email)
            print(f"Created student: {student.id} - {student.name}")
        elif choice == "2":
            students = Student.get_all()
            for s in students:
                print(f"{s.id}: {s.name} ({s.email})")
        elif choice == "3":
            sid = int(input("Student ID: "))
            s = Student.find_by_id(sid)
            if s:
                print(f"{s.id}: {s.name} ({s.email})")
            else:
                print("Student not found")
        elif choice == "4":
            sid = int(input("Student ID to delete: "))
            if Student.delete(sid):
                print("Deleted successfully")
            else:
                print("Student not found")
        elif choice == "5":
            sid = int(input("Student ID to view trades: "))
            s = Student.find_by_id(sid)
            if s:
                for t in s.trades:
                    print(f"{t.id}: {t.pair} {t.trade_type} Entry:{t.entry} Exit:{t.exit} Result:{t.result}")
            else:
                print("Student not found")
        elif choice == "6":
            sid = int(input("Student ID for this trade: "))
            pair = input("Trade pair: ")
            ttype = input("Trade type (buy/sell): ")
            entry = input("Entry price: ")
            exitp = input("Exit price: ")
            result = input("Result: ")
            trade = Trade.create(pair, ttype, entry, exitp, result, sid)
            print(f"Created trade {trade.id} for student {sid}")
        elif choice == "7":
            trades = Trade.get_all()
            for t in trades:
                print(f"{t.id}: {t.pair} {t.trade_type} Entry:{t.entry} Exit:{t.exit} Student ID:{t.student_id}")
        elif choice == "8":
            tid = int(input("Trade ID: "))
            t = Trade.find_by_id(tid)
            if t:
                print(f"{t.id}: {t.pair} {t.trade_type} Entry:{t.entry} Exit:{t.exit} Result:{t.result} Student ID:{t.student_id}")
            else:
                print("Trade not found")
        elif choice == "9":
            tid = int(input("Trade ID to delete: "))
            if Trade.delete(tid):
                print("Deleted successfully")
            else:
                print("Trade not found")
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()