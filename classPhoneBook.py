
class PhoneBook:
    def __init__(self, name, phone, homePhone=None, address=None):
        self.name = name
        self.phone = phone
        self.homePhone = homePhone
        self.address = address

    def to_dict(self):
        return {
            'name': self.name,
            'phone': self.phone,
            'homePhone': self.homePhone if self.homePhone else "",
            'address': self.address
        }