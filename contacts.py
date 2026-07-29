#contacts.py
#A simple contact book program
contacts={}
def add_contact(name,phone):
    contacts[name]=phone
def search_contact(name):
    return contacts.get(name, "not found")
if __name__ =="__main__":
    add_contact("arun","9876543210")
    add_contact("priya","9123456780")
    print("arun's number:",search_contact("arun"))
    print("search kabir:",search_contact("kabir"))