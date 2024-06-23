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



#repairs/parts/inventory table

#mamy duży warsztat - zmniejszyłbym liczbę pracowników do 30/40 mam rozpisane wszystkie stanowiska jakby co - więc najlepiej, żeby zajmował się naprawami szybkimi
#zawieszenie, hamulce, opony. I teraz tak:
#dla uproszczenie przyjmujemy, że każda część pasuje do każdego samochodu. Wiemy, że nie jest to zgodne z prawdą do końca, ale byśmy się pochlastali. To samo z rodzajami oleju

repair_type = ['suspension', 'brake', 'tires', 'fluids']
suspension_parts = ['shock absorber front', "shock absorber rear", "spring front", "spring rear", "swingarm",  "stabilizer link", 'tie rod', "wheel bearing front", "wheel bearing rear"]
suspension_parts_prob = [0.075, 0.075, 0.075, 0.075, 0.3, 0.05, 0.25, 0.05, 0.05]

brakes_parts = ["disc front", "disc rear", "pads front", "pads rear", "cables", "caliper"]
brakes_parts_prob = [0.2, 0.2, 0.2, 0.2, 0.1, 0.1]

fluids_parts = ["brake", 'radiator', 'engine oil', 'gear oil', 'oil filter', 'air filter', 'fuel filter'] #tutaj bez prawdo jeszcze
def simulate_repair():
    if repair_type == "S":
        prob = np.random.random()
        if prob < 0.05:
            full_suspension_repair = True
        elif prob < 0.15:
            prob2 = np.random.choice(["left","right"])
            prob3 = np.random.choice(["upper", "rear"])
            full_suspension_one_side = True
        elif prob < 0.35:
            prob2 = np.random.choice(["left","right"])
            prob3 = np.random.choice(["upper", "rear"])
            double_suspension_one_side = True
        else:
            prob2 = np.random.choice(["left","right"])
            prob3 = np.random.choice(["upper", "rear"])
            one_suspensions_part_one_side = True

            


    if repair_type == "B":
        #tu wymieniamy obydwa, bo tak się robi xD
        brake_repair_and_brake_oil = True

    if repair_type == "T":
        # tu się wymienia parami, więc 2 opony
        pass
    if repair_type == "F":
        #tu jeszcze nie jestem pewien
        pass

