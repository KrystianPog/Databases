from faker import Faker
import numpy as np

fake = Faker('pl_PL', use_weighting=True)

# customers table
customers = []
number_of_customers = int(np.random.normal(1000, 5))

for customer_id in range(number_of_customers):
    gender = np.random.rand()

    if gender <= 0.517:
        first_name = fake.first_name_female()
        last_name = fake.last_name_female()
        gender = "F"

    else:
        first_name = fake.first_name_male()
        last_name = fake.first_name_male()
        gender = "M"

    birth_date = str(fake.date_of_birth(minimum_age=18, maximum_age=80))
    phone = fake.phone_number()

    customers.append((customer_id + 1, first_name, last_name, birth_date, gender, phone))


# staff table
staff = []
number_of_staff = int(np.random.normal(40,3))

for staf_id in range(number_of_staff):
    gender = np.random.rand()

    if gender <= 0.517:
        first_name = fake.first_name_female()
        last_name = fake.last_name_female()
        gender = "F"

    else:
        first_name = fake.first_name_male()
        last_name = fake.first_name_male()
        gender = "M"

    birth_date = str(fake.date_of_birth(minimum_age=22, maximum_age=60))

    fired = np.random.rand()


print(type(fake.date_of_birth(minimum_age=25, maximum_age=50)))