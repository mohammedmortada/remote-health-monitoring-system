# main.py - Remote Health Monitoring System (Simplified)
from datetime import datetime, timedelta


class Patient:
    def __init__(self, patient_id, name, age, condition):
        self.patient_id = patient_id
        self.name = name
        self.age = age
        self.condition = condition
        self.vital_signs_history = []
        self.recommendations = []
    
    def view_vital_signs(self):
        if not self.vital_signs_history:
            print(f"\n[{self.name}] No vital signs recorded yet.")
            return
        print(f"\n{'='*60}\nVital Signs for {self.name}\n{'='*60}")
        for vs in self.vital_signs_history:
            print(f"{vs}")
    
    def receive_recommendation(self, recommendation):
        self.recommendations.append(recommendation)
        print(f"\n[{self.name}] Received: {recommendation.description}")


class VitalSign:
    def __init__(self, vital_sign_id, time_stamp, heart_rate, blood_pressure, temperature):
        self.vital_sign_id = vital_sign_id
        self.time_stamp = time_stamp
        self.heart_rate = heart_rate
        self.blood_pressure = blood_pressure
        self.temperature = temperature
    
    def is_abnormal(self):
        abnormal = False
        if self.heart_rate < 60 or self.heart_rate > 100:
            abnormal = True
            print(f"  ⚠️ Heart rate abnormal: {self.heart_rate} bpm")
        if self.temperature < 36.1 or self.temperature > 37.2:
            abnormal = True
            print(f"  ⚠️ Temperature abnormal: {self.temperature}°C")
        try:
            systolic = int(self.blood_pressure.split('/')[0])
            if systolic < 90 or systolic > 140:
                abnormal = True
                print(f"  ⚠️ Blood pressure abnormal: {self.blood_pressure}")
        except:
            pass
        return abnormal
    
    def __str__(self):
        return f"HR: {self.heart_rate}, BP: {self.blood_pressure}, Temp: {self.temperature}°C"


class WearDevice:
    def __init__(self, device_id, device_type, battery_level):
        self.device_id = device_id
        self.device_type = device_type
        self.battery_level = battery_level
        self.patient = None
    
    def assign_to_patient(self, patient):
        self.patient = patient
        print(f"\n✓ {self.device_type} assigned to {patient.name}")
    
    def record_vital_signs(self, heart_rate, blood_pressure, temperature):
        vs = VitalSign(f"VS_{datetime.now().strftime('%H%M%S')}", 
                       datetime.now(), heart_rate, blood_pressure, temperature)
        print(f"\n📊 {self.device_type} recorded: {vs}")
        return vs
    
    def send_data(self, vital_sign, monitoring_system):
        monitoring_system.receive_data(vital_sign, self.patient)


class Alert:
    def __init__(self, alert_id, severity, message, time_stamp):
        self.alert_id = alert_id
        self.severity = severity
        self.message = message
        self.time_stamp = time_stamp
    
    def send_to_doctor(self, doctor, patient, vital_sign):
        print(f"\n🚨 ALERT to Dr. {doctor.name}: {self.message}")
        doctor.review_patient(patient, vital_sign)


class Recommendation:
    def __init__(self, recommendation_id, description, date):
        self.recommendation_id = recommendation_id
        self.description = description
        self.date = date


class Appointment:
    def __init__(self, appointment_id, date, status):
        self.appointment_id = appointment_id
        self.date = date
        self.status = status


class Doctor:
    def __init__(self, doctor_id, name, specialization):
        self.doctor_id = doctor_id
        self.name = name
        self.specialization = specialization
        self.patients_under_care = []
    
    def add_patient(self, patient):
        if patient not in self.patients_under_care:
            self.patients_under_care.append(patient)
    
    def review_patient(self, patient, vital_sign):
        self.add_patient(patient)
        rec_text = "Rest and monitor closely" if vital_sign.is_abnormal() else "Continue normal routine"
        recommendation = Recommendation(f"REC_{datetime.now().strftime('%H%M%S')}", rec_text, datetime.now())
        patient.receive_recommendation(recommendation)
        if vital_sign.is_abnormal():
            print(f"📅 Follow-up scheduled for {patient.name} in 3 days")


class MonitoringSystem:
    def __init__(self, system_id):
        self.system_id = system_id
        self.alerts = []
        self.doctors = []
    
    def register_doctor(self, doctor):
        self.doctors.append(doctor)
        print(f"✓ Dr. {doctor.name} registered")
    
    def receive_data(self, vital_sign, patient):
        print(f"\n💻 System received data from {patient.name}")
        patient.vital_signs_history.append(vital_sign)
        self.analyze_data(vital_sign, patient)
    
    def analyze_data(self, vital_sign, patient):
        if vital_sign.is_abnormal():
            alert = Alert(f"ALERT_{len(self.alerts)+1}", "HIGH", 
                         f"Abnormal vitals for {patient.name}", vital_sign.time_stamp)
            self.alerts.append(alert)
            for doctor in self.doctors:
                alert.send_to_doctor(doctor, patient, vital_sign)
        else:
            print("✅ All vital signs normal")


# DEMONSTRATION
def main():
    print("\n" + "="*60)
    print("REMOTE HEALTH MONITORING SYSTEM".center(60))
    print("="*60 + "\n")
    
    # Setup
    system = MonitoringSystem("RHMS_001")
    doctor = Doctor("DOC_001", "Sarah Johnson", "Cardiologist")
    system.register_doctor(doctor)
    
    patient1 = Patient("PAT_001", "John Smith", 45, "Hypertension")
    patient2 = Patient("PAT_002", "Emily Davis", 62, "Diabetes")
    
    device1 = WearDevice("DEV_001", "Smartwatch", 85)
    device2 = WearDevice("DEV_002", "Fitness Band", 92)
    
    device1.assign_to_patient(patient1)
    device2.assign_to_patient(patient2)
    
    # Normal readings
    print("\n--- SCENARIO 1: Normal Readings ---")
    vs1 = device1.record_vital_signs(72, "118/76", 36.8)
    device1.send_data(vs1, system)
    
    # Abnormal readings
    print("\n--- SCENARIO 2: Abnormal Readings ---")
    vs2 = device2.record_vital_signs(115, "145/92", 38.2)
    device2.send_data(vs2, system)
    
    # View history
    print("\n--- PATIENT HISTORY ---")
    patient1.view_vital_signs()
    patient2.view_vital_signs()
    
    # Statistics
    print("\n--- SYSTEM SUMMARY ---")
    print(f"Total Alerts: {len(system.alerts)}")
    print(f"Patients Under Care: {len(doctor.patients_under_care)}")
    print(f"Recommendations Given: {len(patient1.recommendations) + len(patient2.recommendations)}")
    
    print("\n" + "="*60)
    print("DEMONSTRATION COMPLETE".center(60))
    print("="*60 + "\n")


if __name__ == "__main__":
    main()