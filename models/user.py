from faker import Faker

fake = Faker()

class User:

    def __init__(self):
        self.first_name = fake.first_name()
        self.last_name = fake.last_name()
        self.email = fake.unique.email()
        self.password = "Test12345!"