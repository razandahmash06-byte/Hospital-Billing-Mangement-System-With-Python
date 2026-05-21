

# =================== Department ===================
class Department:
    def __init__(self, name: str):
        self._name = name
        self._nurses = []
        self._services = []

    @property
    def name(self):
        return self._name

    @property
    def nurses(self):
        return self._nurses.copy()

    @property
    def services(self):
        return self._services.copy()

    def add_nurse(self, nurse):
        if isinstance(nurse, Nurse) and nurse not in self._nurses:
            self._nurses.append(nurse)
            print(f"Nurse {nurse.name} added to {self.name} department.")
        else:
            print(f"Nurse {nurse.name} is already in {self.name} department or invalid.")

    def add_service(self, service):
        if isinstance(service, Service) and service not in self._services:
            self._services.append(service)
            print(f"Service {service.name} added to {self.name} department.")
        else:
            print(f"Service {service.name} is already in {self.name} department or invalid.")

    def list_info(self):
        print(f"\nDepartment: {self.name}")
        print("Nurses:")
        for n in self._nurses:
            print(f"- {n.name} (ID: {n.nurse_id})")
        print("Services:")
        for s in self._services:
            print(f"- {s.name} ({s.price} SAR)")

# =================== Service & Medicine ===================
class Service:
    def __init__(self, name: str, price: float):
        self._name = name
        self._price = float(price)

    @property
    def name(self):
        return self._name

    @property
    def price(self):
        return self._price

class Medicine:
    def __init__(self, name: str, price: float):
        self._name = name
        self._price = float(price)

    @property
    def name(self):
        return self._name

    @property
    def price(self):
        return self._price

# =================== Bill (Abstract) ===================
class Bill(ABC):
    bill_counter = 0

    def __init__(self, patient: Patient, items: list):
        Bill.bill_counter += 1
        self._id = Bill.bill_counter
        self._date = datetime.now().strftime("%Y-%m-%d")
        self._patient = patient
        self._items = items
        self._total = 0.0

    @property
    def id(self):
        return self._id

    @property
    def date(self):
        return self._date

    @property
    def patient(self):
        return self._patient

    @property
    def items(self):
        return self._items

    @property
    def total(self):
        return self._total

    @abstractmethod
    def calculate_total(self):
        pass

    def generate_invoice(self):
        self._total = self.calculate_total()
        print(f"\nInvoice ID: {self.id}")
        print(f"Date: {self.date}")
        print(f"Patient: {self.patient.name} (ID: {self.patient.patient_id})")
        print("Items:")
        for item in self.items:
            print(f"- {item.name}: {item.price} SAR")
        print(f"Total: {self.total:.2f} SAR")

# =================== HospitalBill ===================
class HospitalBill(Bill):
    def __init__(self, patient: Patient, services: list):
        super().__init__(patient, services)

    def calculate_total(self):
        total = sum(service.price for service in self.items)
        tax = total * 0.05
        return total + tax

# =================== Prescription ===================
class Prescription:
    def __init__(self, patient: Patient, doctor_name: str):
        self._patient = patient
        self._doctor_name = doctor_name
        self._medicines = []

    @property
    def patient(self):
        return self._patient

    @property
    def doctor_name(self):
        return self._doctor_name

    @property
    def medicines(self):
        return self._medicines

    def add_medicine(self, medicine: Medicine):
        self._medicines.append(medicine)

    def get_summary(self):
        print(f"Prescription for: {self.patient.name}")
        print(f"Prescribed by: Dr. {self.doctor_name}")
        print("Medicines:")
        for med in self.medicines:
            print(f"- {med.name}: {med.price} SAR")

# =================== PharmacyBill ===================
class PharmacyBill(Bill):
    def __init__(self, prescription: Prescription):
        super().__init__(prescription.patient, prescription.medicines)
        self._prescription = prescription

    def calculate_total(self):
        return sum(medicine.price for medicine in self.items)

    def generate_invoice(self):
        self._total = self.calculate_total()
        print(f"\nInvoice ID: {self.id}")
        print(f"Date: {self.date}")
        print(f"Patient: {self.patient.name} (ID: {self.patient.patient_id})")
        print(f"Prescribed by: Dr. {self._prescription.doctor_name}")
        print("Medicines:")
        for item in self.items:
            print(f"- {item.name}: {item.price} SAR")
        print(f"Total: {self.total:.2f} SAR")

# =================== HospitalManager & HospitalSystem ===================
# ... باقي الكود الخاص بالإدارة والفوترة (يمكن إعادة استخدامه كما في الكود السابق)
# =================== HospitalManager ===================
class HospitalManager:
    def __init__(self):
        self.doctors_list = []
        self.nurses_list = []
        self.patients_list = []
        self.departments = []

    # -------- Doctor methods --------
    def add_doctor(self, name=None, age=None, phone=None, salary=None, specialty=None):
        if name is None:
            print("\n=== Add New Doctor ===")
            name = input("Enter doctor's name: ")
            age = int(input("Enter doctor's age: "))
            phone = input("Enter doctor's phone: ")
            salary = float(input("Enter doctor's salary: "))
            specialty = input("Enter doctor's specialty: ")
        doctor = Doctor(name, age, phone, salary, specialty)
        self.doctors_list.append(doctor)
        print(f"Doctor {doctor.name} added with ID {doctor.doctor_id}")

    def remove_doctor(self, name):
        removed = False
        for doctor in self.doctors_list:
            if doctor.name.lower() == name.lower():
                self.doctors_list.remove(doctor)
                print(f"Doctor {name} removed successfully.")
                removed = True
                break
        if not removed:
            print(f"Doctor '{name}' not found.")

    # -------- Nurse methods --------
    def add_nurse(self, name=None, age=None, phone=None, salary=None, department=None):
        if name is None:
            print("\n=== Add New Nurse ===")
            name = input("Enter nurse's name: ")
            age = int(input("Enter nurse's age: "))
            phone = input("Enter nurse's phone: ")
            salary = float(input("Enter nurse's salary: "))
            department = input("Enter nurse's department: ")
        nurse = Nurse(name, age, phone, salary, department)
        self.nurses_list.append(nurse)
        print(f"Nurse {nurse.name} added with ID {nurse.nurse_id}")

    def remove_nurse(self, name):
        removed = False
        for nurse in self.nurses_list:
            if nurse.name.lower() == name.lower():
                self.nurses_list.remove(nurse)
                print(f"Nurse {name} removed successfully.")
                removed = True
                break
        if not removed:
            print(f"Nurse '{name}' not found.")

    # -------- Patient methods --------
    def add_patient(self, name=None, age=None, phone=None):
        if name is None:
            print("\n=== Add New Patient ===")
            name = input("Enter patient's name: ")
            age = int(input("Enter patient's age: "))
            phone = input("Enter patient's phone: ")
        patient = Patient(name, age, phone)
        self.patients_list.append(patient)
        print(f"Patient {patient.name} added with ID {patient.patient_id}")
        return patient

    def remove_patient(self, name):
        removed = False
        for patient in self.patients_list:
            if patient.name.lower() == name.lower():
                self.patients_list.remove(patient)
                print(f"Patient {name} removed successfully.")
                removed = True
                break
        if not removed:
            print(f"Patient '{name}' not found.")

    # -------- Display / Search --------
    def list_doctors(self):
        if not self.doctors_list:
            print("No doctors available.")
        else:
            for d in self.doctors_list:
                d.display_info()
                print("-" * 30)

    def list_nurses(self):
        if not self.nurses_list:
            print("No nurses available.")
        else:
            for n in self.nurses_list:
                n.display_info()
                print("-" * 30)

    def list_patients(self):
        if not self.patients_list:
            print("No patients available.")
        else:
            for p in self.patients_list:
                p.display_info()
                print("-" * 30)

    def find_patient_by_name(self, name):
        return Patient.search(self.patients_list, name)

    def find_doctor_by_name(self, name):
        return Doctor.search(self.doctors_list, name)

    # -------- Departments (basic) --------
    def add_department(self, dept_name):
        dept = Department(dept_name)
        self.departments.append(dept)
        print(f"Department {dept_name} added.")
        return dept

# =================== HospitalSystem ===================
class HospitalSystem:
    def __init__(self):
        self.manager = HospitalManager()
        self.bills = []

    def choose_or_create_patient(self):
        print("\nChoose patient option:")
        print("1. Select existing patient")
        print("2. Create new patient")
        choice = input("Enter choice (1 or 2): ").strip()
        if choice == "1":
            if not self.manager.patients_list:
                print("No existing patients. Please create a new patient.")
                return self.manager.add_patient()
            for idx, p in enumerate(self.manager.patients_list, start=1):
                print(f"{idx}. {p.name} (ID: {p.patient_id})")
            idx = int(input("Enter patient number: ")) - 1
            if 0 <= idx < len(self.manager.patients_list):
                return self.manager.patients_list[idx]
            else:
                print("Invalid selection. Creating new patient.")
                return self.manager.add_patient()
        else:
            return self.manager.add_patient()

    def create_new_bill(self):
        print("\nChoose bill type:")
        print("1. Hospital Bill (services)")
        print("2. Pharmacy Bill (prescription)")
        bill_type = input("Enter your choice (1 or 2): ").strip()
        patient = self.choose_or_create_patient()
        if bill_type == "1":
            num_services = int(input("How many services to add? "))
            services = []
            for i in range(num_services):
                print(f"\nService #{i+1}")
                sname = input("Enter service name: ")
                price = float(input("Enter service price: "))
                services.append(Service(sname, price))
            return HospitalBill(patient, services)
        elif bill_type == "2":
            doctor_name = input("Enter prescribing doctor's name: ")
            prescription = Prescription(patient, doctor_name)
            num_meds = int(input("How many medicines to add? "))
            for i in range(num_meds):
                print(f"\nMedicine #{i+1}")
                mname = input("Enter medicine name: ")
                price = float(input("Enter medicine price: "))
                prescription.add_medicine(Medicine(mname, price))
            return PharmacyBill(prescription)
        else:
            print("Invalid bill type.")
            return None

    # def billing_menu(self):
    #     while True:
    #         print("\n--- Billing System ---")
    #         print("1. Add new bill")
    #         print("2. View all bills")
    #         print("0. Back to Main Menu")
    #         choice = input("Enter your choice: ").strip()
    #         if choice == "0":
    #             break
    #         elif choice == "1":
    #             bill = self.create_new_bill()
    #             if bill:
    #                 self.bills.append(bill)
    #                 print("✅ Bill added successfully.")
    #         elif choice == "2":
    #             if not self.bills:
    #                 print("No bills found.")
    #             else:
    #                 for i, bill in enumerate(self.bills, start=1):
    #                     print(f"\nBill #{i}")
    #                     bill.generate_invoice()
    #         else:
    #             print("Invalid choice!")

# =================== HospitalManager ===================
class HospitalManager:
    def __init__(self):
        self.doctors_list = []
        self.nurses_list = []
        self.patients_list = []
        self.departments = []

    # -------- Doctor methods --------
    def add_doctor(self, name=None, age=None, phone=None, salary=None, specialty=None):
        if name is None:
            print("\n=== Add New Doctor ===")
            name = input("Enter doctor's name: ")
            age = int(input("Enter doctor's age: "))
            phone = input("Enter doctor's phone: ")
            salary = float(input("Enter doctor's salary: "))
            specialty = input("Enter doctor's specialty: ")
        doctor = Doctor(name, age, phone, salary, specialty)
        self.doctors_list.append(doctor)
        print(f"Doctor {doctor.name} added with ID {doctor.doctor_id}")

    def remove_doctor(self, name):
        removed = False
        for doctor in self.doctors_list:
            if doctor.name.lower() == name.lower():
                self.doctors_list.remove(doctor)
                print(f"Doctor {name} removed successfully.")
                removed = True
                break
        if not removed:
            print(f"Doctor '{name}' not found.")

    # -------- Nurse methods --------
    def add_nurse(self, name=None, age=None, phone=None, salary=None, department=None):
        if name is None:
            print("\n=== Add New Nurse ===")
            name = input("Enter nurse's name: ")
            age = int(input("Enter nurse's age: "))
            phone = input("Enter nurse's phone: ")
            salary = float(input("Enter nurse's salary: "))
            department = input("Enter nurse's department: ")
        nurse = Nurse(name, age, phone, salary, department)
        self.nurses_list.append(nurse)
        print(f"Nurse {nurse.name} added with ID {nurse.nurse_id}")

    def remove_nurse(self, name):
        removed = False
        for nurse in self.nurses_list:
            if nurse.name.lower() == name.lower():
                self.nurses_list.remove(nurse)
                print(f"Nurse {name} removed successfully.")
                removed = True
                break
        if not removed:
            print(f"Nurse '{name}' not found.")

    # -------- Patient methods --------
    def add_patient(self, name=None, age=None, phone=None):
        if name is None:
            print("\n=== Add New Patient ===")
            name = input("Enter patient's name: ")
            age = int(input("Enter patient's age: "))
            phone = input("Enter patient's phone: ")
        patient = Patient(name, age, phone)
        self.patients_list.append(patient)
        print(f"Patient {patient.name} added with ID {patient.patient_id}")
        return patient

    def remove_patient(self, name):
        removed = False
        for patient in self.patients_list:
            if patient.name.lower() == name.lower():
                self.patients_list.remove(patient)
                print(f"Patient {name} removed successfully.")
                removed = True
                break
        if not removed:
            print(f"Patient '{name}' not found.")

    # -------- Display / Search --------
    def list_doctors(self):
        if not self.doctors_list:
            print("No doctors available.")
        else:
            for d in self.doctors_list:
                d.display_info()
                print("-" * 30)

    def list_nurses(self):
        if not self.nurses_list:
            print("No nurses available.")
        else:
            for n in self.nurses_list:
                n.display_info()
                print("-" * 30)

    def list_patients(self):
        if not self.patients_list:
            print("No patients available.")
        else:
            for p in self.patients_list:
                p.display_info()
                print("-" * 30)

    def find_patient_by_name(self, name):
        return Patient.search(self.patients_list, name)

    def find_doctor_by_name(self, name):
        return Doctor.search(self.doctors_list, name)

    # -------- Departments (basic) --------
    def add_department(self, dept_name):
        dept = Department(dept_name)
        self.departments.append(dept)
        print(f"Department {dept_name} added.")
        return dept

# =================== HospitalSystem ===================
# =================== HospitalSystem (Updated Billing) ===================
class HospitalSystem:
    def __init__(self):
        self.manager = HospitalManager()
        self.bills = []

    # -------- Choose or create patient ----------
    def choose_or_create_patient(self):
        print("\nChoose patient option:")
        print("1. Select existing patient")
        print("2. Create new patient")
        choice = input("Enter choice (1 or 2): ").strip()
        if choice == "1":
            if not self.manager.patients_list:
                print("No existing patients. Creating new patient.")
                return self.manager.add_patient()
            for idx, p in enumerate(self.manager.patients_list, start=1):
                print(f"{idx}. {p.name} (ID: {p.patient_id})")
            idx = int(input("Enter patient number: ")) - 1
            if 0 <= idx < len(self.manager.patients_list):
                return self.manager.patients_list[idx]
            else:
                print("Invalid selection. Creating new patient.")
                return self.manager.add_patient()
        else:
            return self.manager.add_patient()

    # -------- Create new bill ----------
    def create_new_bill(self):
        print("\nChoose bill type:")
        print("1. Hospital Bill (services)")
        print("2. Pharmacy Bill (prescription)")
        bill_type = input("Enter your choice (1 or 2): ").strip()
        patient = self.choose_or_create_patient()

        if bill_type == "1":
            num_services = int(input("How many services to add? "))
            services = []
            for i in range(num_services):
                print(f"\nService #{i+1}")
                sname = input("Enter service name: ")
                price = float(input("Enter service price: "))
                services.append(Service(sname, price))
            return HospitalBill(patient, services)

        elif bill_type == "2":
            doctor_name = input("Enter prescribing doctor's name: ")
            prescription = Prescription(patient, doctor_name)
            num_meds = int(input("How many medicines to add? "))
            for i in range(num_meds):
                print(f"\nMedicine #{i+1}")
                mname = input("Enter medicine name: ")
                price = float(input("Enter medicine price: "))
                prescription.add_medicine(Medicine(mname, price))
            return PharmacyBill(prescription)
        else:
            print("Invalid bill type.")
            return None

    # -------- Billing menu (Full CRUD & Search) ----------
    def billing_menu(self):
        while True:
            print("\n--- Billing System ---")
            print("1. Add new bill")
            print("2. View all bills")
            print("3. Edit a bill")
            print("4. Delete a bill")
            print("5. Search bills by patient or doctor name")
            print("6. Count of bills currently stored")
            print("7. Total number of bills ever created")
            print("8. Count bills by type")
            print("9. Search bills by date")  
            print("0. Back to Main Menu")
            choice = input("Enter your choice: ").strip()

            if choice == "0":
                break

            # -------- Add --------
            elif choice == "1":
                bill = self.create_new_bill()
                if bill:
                    self.bills.append(bill)
                    print("✅ Bill added successfully.")

            # -------- View all --------
            elif choice == "2":
                if not self.bills:
                    print("No bills found.")
                else:
                    for i, bill in enumerate(self.bills, start=1):
                        print(f"\nBill #{i}")
                        bill.generate_invoice()

            # -------- Edit --------
            elif choice == "3":
                if not self.bills:
                    print("No bills to edit.")
                    continue
                index = int(input("Enter bill number to edit: ")) - 1
                if 0 <= index < len(self.bills):
                    print("Creating new bill to replace the old one...")
                    new_bill = self.create_new_bill()
                    if new_bill:
                        self.bills[index] = new_bill
                        print("✏️ Bill updated successfully.")
                else:
                    print("Invalid bill number.")

            # -------- Delete --------
            elif choice == "4":
                if not self.bills:
                    print("No bills to delete.")
                    continue
                index = int(input("Enter bill number to delete: ")) - 1
                if 0 <= index < len(self.bills):
                    del self.bills[index]
                    print("❌ Bill deleted successfully.")
                else:
                    print("Invalid bill number.")

            # -------- Search --------
            elif choice == "5":
                keyword = input("Enter patient or doctor name to search: ").lower()
                found = False
                for i, bill in enumerate(self.bills, start=1):
                    patient_name = bill.patient.name.lower()
                    doctor_name = ""
                    if isinstance(bill, PharmacyBill):
                        doctor_name = bill._prescription.doctor_name.lower()
                    if keyword in patient_name or keyword in doctor_name:
                        print(f"\nBill #{i}")
                        bill.generate_invoice()
                        found = True
                if not found:
                    print("No matching bills found.")

            # -------- Count currently stored --------
            elif choice == "6":
                print(f"📊 Total number of bills currently stored: {len(self.bills)}")

            # -------- Total ever created --------
            elif choice == "7":
                print(f"🧾 Total number of bills ever created: {Bill.bill_counter}")

            # -------- Count by type --------
            elif choice == "8":
                hospital_count = sum(1 for b in self.bills if isinstance(b, HospitalBill))
                pharmacy_count = sum(1 for b in self.bills if isinstance(b, PharmacyBill))
                print("\n📊 Bill Count by Type:")
                print(f"- Hospital Bills: {hospital_count}")
                print(f"- Pharmacy Bills: {pharmacy_count}")
                print(f"- Other Bills: {len(self.bills) - hospital_count - pharmacy_count}")
            elif choice == "9":
                search_date = input("Enter date to search (YYYY-MM-DD): ").strip()
    # تحقق من صيغة التاريخ
                try:
                    datetime.strptime(search_date, "%Y-%m-%d")
                except ValueError:
                    print("Invalid date format! Use YYYY-MM-DD.")
                    continue  # إذا التاريخ خطأ، ارجع لبداية القائمة ولا تكمل البحث

    # البحث عن الفواتير
                found = False
                for i, bill in enumerate(self.bills, start=1):
                    if bill.date == search_date:
                        print(f"\nBill #{i}")
                        bill.generate_invoice()
                        found = True

                if not found:
                    print("No bills found on this date.")


            else:
                print("Invalid choice! Try again.")


# =================== بيانات ثابتة للمستشفى ===================
HOSPITAL_INFO = ("Al-Salam Hospital", "Sana'a, Yemen", 120)  # name, location, capacity

# طباعة البيانات
print(f"Hospital_NAME: {HOSPITAL_INFO[0]}")
print(f"Location: {HOSPITAL_INFO[1]}")
print(f"Capacity: {HOSPITAL_INFO[2]} beds")
 
# =================== Main Menu ===================
def main():
    system = HospitalSystem()
    while True:
        print("""
======= Hospital Management System =======
1. Manage Staff & Patients
2. Manage Billing System
3. Exit
""")
        choice = input("Choose a category (1-3): ").strip()
        if choice == "1":
            while True:
                print("""
======= Staff & Patient Management =======
1. List Doctors
2. List Nurses
3. List Patients
4. Add Doctor
5. Add Nurse
6. Add Patient
7. Remove Doctor
8. Remove Nurse
9. Remove Patient
0. Back to Main Menu
""")
                s_choice = input("Enter your choice (0-9): ").strip()
                if s_choice == "0":
                    break
                elif s_choice == "1":
                    system.manager.list_doctors()
                elif s_choice == "2":
                    system.manager.list_nurses()
                elif s_choice == "3":
                    system.manager.list_patients()
                elif s_choice == "4":
                    system.manager.add_doctor()
                elif s_choice == "5":
                    system.manager.add_nurse()
                elif s_choice == "6":
                    system.manager.add_patient()
                elif s_choice == "7":
                    name = input("Enter doctor name to remove: ")
                    system.manager.remove_doctor(name)
                elif s_choice == "8":
                    name = input("Enter nurse name to remove: ")
                    system.manager.remove_nurse(name)
                elif s_choice == "9":
                    name = input("Enter patient name to remove: ")
                    system.manager.remove_patient(name)
                else:
                    print("Invalid input!")
        elif choice == "2":
            system.billing_menu()
        elif choice == "3":
            print("Exiting system...")
            break
        else:
            print("Invalid input!")

if __name__ == "__main__":
    main()
