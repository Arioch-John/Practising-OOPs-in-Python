class Person:
    def __init__ (self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender
    
    def display_info(self):
        print(f"{self.name} is {self.gender} of age {self.age} years.")


class Patient(Person):
    def __init__ (self, name, age, gender, patient_id, disease, admitted_days):
        super(). __init__ (name, age, gender)
        self.patient_id = patient_id
        self.disease = disease
        self.admitted_days = admitted_days
        self.is_admitted = True
        self.assigned_doctor = None
        self.rate_per_day = 0

    def admit(self, days):
        if self.is_admitted:
            self.admitted_days = days
            print(f"Patient {self.name} having the disease {self.disease} has been admitted for {days} days.")

    def assign_doctor(self, doctor):
        self.assigned_doctor = doctor
        print(f"For Patient {self.name} having ID {self.patient_id}- Doctor {doctor.name} has been assigned.")

    def discharge(self):
        self.is_admitted = False
        print(f"This ({self.name}) Patient has now been discharged.")

    def generate_bill(self, rate_per_day):
        self.rate_per_day = rate_per_day
        cost = self.rate_per_day * self.admitted_days
        print(f"Patient {self.name} has been charged {cost} for being taken care of for {self.admitted_days} days.")
        return cost
    
    def display_info(self):
        print(f"Patient {self.name} having ID {self.patient_id} was charged {self.rate_per_day * self.admitted_days}. {self.name} had disease {self.disease} and was taken care of for {self.admitted_days} days.")


class Doctor(Person):
    def __init__ (self, name, age, gender, doctor_id, specialization):
        super(). __init__ (name, age, gender)
        self.doctor_id = doctor_id
        self.specialization = specialization

    def display_info(self):
        print(f"Doctor {self.name} having ID of {self.doctor_id}, has done speicalization in {self.specialization}.")


class Hospital:
    def __init__ (self):
        self.patients = []
        self.doctors = []
        self.revenue = 0

    def add_patient(self, patient):
        self.patients.append(patient)

    def add_doctor(self, doctor):
        self.doctors.append(doctor)

    def assign_doctor_to_patient(self, patient_id, doctor_id):
        patient = next((p for p in self.patients if p.patient_id == patient_id), None)
        doctor = next((d for d in self.doctors if d.doctor_id == doctor_id), None)
        if not patient:
            print("Patient not found.")
            return
        if not doctor:
            print("Doctor not found.")
            return
        patient.assign_doctor(doctor)
    
    def discharge_patient(self, patient_id):
        for patient in self.patients:
            if patient.patient_id == patient_id:
                if patient.is_admitted:
                    patient.discharge()
                    self.revenue += patient.generate_bill(patient.rate_per_day)
                    self.patients.remove(patient)
                    return
            else:
                print("This Patient is already discharged.")
                return
            print("This patient is not found.")
    
    def show_all_patients(self):
        print("Patients we have:")
        for patient in self.patients:
            patient.display_info()

    def show_all_doctors(self):
        print("Our Doctors are.")
        for doctor in self.doctors:
            doctor.display_info()

    def calculate_total_revenue(self):
        print(f"Total Revenue generated is: {self.revenue}")

doc1 = Doctor("Dr. Smith", 45, "Male", "D001", "Cardiology")
doc2 = Doctor("Dr. Jane", 38, "Female", "D002", "Neurology")

pat1 = Patient("Alice", 30, "Female", "P001", "Heart Disease", 5)
pat2 = Patient("Bob", 40, "Male", "P002", "Migraine", 3)

hosp = Hospital()

hosp.add_doctor(doc1)
hosp.add_doctor(doc2)

hosp.add_patient(pat1)
hosp.add_patient(pat2)

hosp.assign_doctor_to_patient("P001", "D001")
hosp.assign_doctor_to_patient("P002", "D002")

pat1.admit(5)

pat1.generate_bill(500)

pat2.admit(3)

pat2.generate_bill(300)

hosp.discharge_patient("P001")

hosp.show_all_patients()

hosp.calculate_total_revenue()