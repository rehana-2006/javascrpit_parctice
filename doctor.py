class AppointmentList:
    def __init__(self):
        self.appointments=[]

class AppointmentBooking(AppointmentList):
    
    def __init__(self):
        super().__init__()
    
    def book_appointment(self,id,patient,doctor,time,status):
        new={"id":id,"patient":patient,"doctor":doctor,"time":time,"status":status}
        self.appointments.append(new)
        print("appointment booked")

    def cancel_appointment(self,id):
        for el in self.appointments:
            if el["id"]==id:
                self.appointments.remove(el)
                print("appointment cancelled")
    

    def reschedule_appointment(self,id,new_time):
        for el in self.appointments:
            if el["id"]==id:
                el["time"]=new_time
                print("you have rescheduled the appointment")


    def view_all_appointments(self):
        print(self.appointments)


rehana=AppointmentBooking()

rehana.book_appointment(1,"prijil","rehana","4:30","booked")

rehana.view_all_appointments()

rehana.cancel_appointment(1)

rehana.view_all_appointments()

rehana.book_appointment(2,"reehan","rehana","3:30","booked")

rehana.view_all_appointments()

rehana.reschedule_appointment(2,"4:30")

rehana.view_all_appointments()