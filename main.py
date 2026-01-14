class Patient:
    def __init__(self, name, age):
        self.name = name
        self.age = age


class Doctor:
    def __init__(self, name, specialty):
        self.name = name
        self.specialty = specialty


class Appointment:
    def __init__(self, date, patient, doctor):
        self.date = date
        self.patient = patient
        self.doctor = doctor

    def show_appointment(self):
        print(f"Sana: {self.date}")
        print(f"Bemor: {self.patient.name}, {self.patient.age} yosh")
        print(f"Shifokor: {self.doctor.name}, {self.doctor.specialty}")
        print("-" * 30)



patient1 = Patient("Laylo", 34)
patient2 = Patient("Jasmin", 28)


doctor1 = Doctor("Dr. Azizov", "Kardiolog")
doctor2 = Doctor("Dr. Karimova", "Nevropatolog")

appointment1 = Appointment("2025-05-23", patient1, doctor1)
appointment2 = Appointment("2025-05-24", patient2, doctor2)

appointment1.show_appointment()
appointment2.show_appointment()