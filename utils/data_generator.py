
from faker import Faker
faker = Faker()

def random_string(length=8):
    # Use Faker for more realistic strings
    return faker.pystr(min_chars=length, max_chars=length)

def random_int(min_value=0, max_value=1000):
    return faker.random_int(min_value=min_value, max_value=max_value)

def random_email():
    return faker.email()

def random_name():
    return faker.name()

def random_address():
    return faker.address()

def random_address():
    return faker.address()
