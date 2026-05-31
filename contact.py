class ContactBook:
    def __init__(self):
        self.contact=[]

    def add_contact(self,name,phone_number,email):
        new={"name":name,"phone_number":phone_number,"email":email}        
        self.contact.append(new)
        print("contact added successfully")

    def get_phone(self,name):
        for el in self.contact:
            if el["name"]==name:
                return el["phone_number"]
            else:
                return "contact not found"


    def update_phone(self,name,phone):
        for el in self.contact:
            if el["name"]==name:
                el["phone_number"]=phone

    def delete_contact(self,name):
        for el in self.contact:
            if el["name"]==name:
                self.contact.remove(el)
                return "Deletion completed"
                break
            else:
                return "contact not found"

    def view_contact(self):
        print(self.contact)


my_book = ContactBook()

my_book.add_contact("John", "9994254379", "alice@email.com")
my_book.add_contact("Bob", "9876543210", "bob@email.com")

print(my_book.get_phone("John"))  # Should output: 123-456-7890
print(my_book.get_phone("Charlie")) # Should output: Contact not found.

print(my_book.update_phone("John","8994254379")) # should update the contact
print(my_book.delete_contact("Bob")) # should delete and print output: "Deletion Completed"

print(my_book.delete_contact("Ram")) # Should Print: Contact Not found

my_book.view_contact()