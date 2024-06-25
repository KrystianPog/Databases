from faker import Faker
import numpy as np
import pandas as pd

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
shock_absorber_front_cost = [60, 120]
shock_absorber_rear_cost = [60, 120]
spring_front_cost = [200,400]
spring_rear_cost = [100,400]
swingarm_cost = [80, 120]
stabilizer_link_cost = [50, 100]
tie_rod_cost = [50, 80]
wheel_bearing_front_cost = [100, 300]
wheel_bearing_rear_cost = [120, 280]
brakes_parts = ["disc front", "disc rear", "pads front", "pads rear", "cables", "caliper"]
brakes_parts_prob = [0.2, 0.2, 0.2, 0.2, 0.1, 0.1]
disc_front_cost = [200,270] #jak są dwie wartości to to jest przedział górny i dolny
disc_rear_cost = [150, 200]
pads_front_cost = [80,120]
pads_rear_cost = [80,120]
cables_cost = 50
caliper_cost = [400, 500]
#caliper cost with brake oil
fluids_parts = ["brake fluid", 'radiator fluid', 'engine oil', 'gear oil', 'oil filter', 'air filter', 'fuel filter'] #tutaj bez prawdo jeszcze
fluids_parts_prob = [0.1, 0.1, 0.1, 0.1, 0.2, 0.2, 0.2]
tire_exchange_cost = [140, 200] # za wszystkie 4 koła
def simulate_repair():
    p = np.random.random()
    if p <0.8:
        repair_type = np.random.choice(["S","T","B","F"],1, p = [0.3,0.2,0.2,0.3])
    elif p <0.99:
        repair_type = np.random.choice(["S",'T',"B","F"],2, replace=False, p = [0.3,0.2,0.2,0.3])
    else:
        repair_type = np.random.choice(["S",'T',"B","F"],3, replace=False, p = [0.3,0.2,0.2,0.3])
    repair_type = [repair_type]

    if "S" in repair_type:
        prob = np.random.random()
        if prob < 0.05:
            full_suspension_repair = True
        elif prob < 0.15:
            prob3 = np.random.choice(["upper", "rear"])
            full_suspension_one_side = True
        elif prob < 0.35:
            prob3 = np.random.choice(["upper", "rear"])
            double_suspension_one_side = True
        else:
            prob3 = np.random.choice(["upper", "rear"])
            one_suspensions_part_one_side = True

            


    if "B" in repair_type:
        prob = np.random.random()
        if prob < 0.15:
            full_brake_repair_and_brake_oil = True
        elif prob < 0.5:
            two_parts_brake_repair_brake_oil = True
        else:
            brake_one_part_repair_and_brake_oil = True

    if "T" in repair_type:
        prob = np.random.random()
        if prob < 0.8:
            full_tire_exchange = True
        else:
            one_pair_exchange = True
    if "F" in repair_type:
        prob = np.random.random()
        if prob < 0.3:
            filters_exchange = True
        elif prob < 0.6:
            double_exchange = True
        else:
            single_exchange = True

repair_time_to_choose_with_holidays = pd.bdate_range(start='1/1/2020', end='6/20/2024')
to_delete_list = ['2020-01-01', '2020-01-06', '2020-4-13', '2020-05-01', '2020-06-11', '2020-11-11', '2020-12-25',
                '2021-01-01', '2021-01-06', '2021-04-05', '2021-05-03', '2021-06-03', '2021-11-01', '2021-11-11',
                '2022-01-06', '2022-04-18', '2022-05-03', '2022-06-16', '2022-08-15', '2022-11-01', '2022-11-11', '2022-12-26',
                '2023-01-06', '2023-04-10', '2023-05-01', '2023-05-03', '2023-06-08', '2023-08-15', '2023-11-01', '2023-11-11', '2023-12-25', '2023-12-26',
                '2024-01-01', '2024-01-06', '2024-04-01', '2024-05-01', '2024-05-03', '2024-05-19', '2024-05-30']
repair_time_to_choose_without_holidays = []
for i in range(len(repair_time_to_choose_with_holidays)):
    if str(repair_time_to_choose_with_holidays[i].date()) not in to_delete_list:
        repair_time_to_choose_without_holidays.append(str(repair_time_to_choose_with_holidays[i].date()))
repair_time = np.random.choice(repair_time_to_choose_without_holidays)
#miejmy 2 pracowników od wymiany opon, 5 od ogólnych napraw, 2 od olejów. Niech wszyscy będą zatrudnieni przed 2020 to będzie łatwo xD
#jako że przedział czasowy jest spory to nie musimy się zajmować tym, że 1 pracownik będzie pracował nad kilkunastoma rzeczami na raz