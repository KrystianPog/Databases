from faker import Faker
from faker_vehicle import vehicles
import numpy as np
import pandas as pd
import datetime
import mysql.connector

fake = Faker('pl_PL', use_weighting=True)

# staff/salaries/address/city table
address_table = []
seen_address = {}
address_id = 0

city_table = []
seen_city = {}
city_id = 0

salaries_table = []

staff_table = []
number_of_staff = 0

while number_of_staff < 30:
    number_of_staff = int(np.random.normal(40,3))

for staf_id in range(1, number_of_staff + 1):
    gender = np.random.rand()

    if gender <= 0.33:
        first_name = fake.first_name_female()
        last_name = fake.last_name_female()
        gender = "F"

    else:
        first_name = fake.first_name_male()
        last_name = fake.last_name_male()
        gender = "M"

    birth_date = fake.date_of_birth(minimum_age=25, maximum_age=60)
    hire_date = fake.date_between(start_date=datetime.date(2020, 1, 1))

    salary = np.random.choice(range(4800, 5500, 5))
    number_of_promotions = np.random.choice([0, 1, 2, 3], p=[0.5, 0.3, 0.15, 0.05])
    fired = np.random.rand()

    if fired <= 0.1:
        leave_date = fake.date_between(start_date=hire_date)
        from_date = hire_date

        for _ in range(number_of_promotions):
            to_date = fake.date_between(start_date=from_date, end_date=leave_date)
            salaries_table.append((staf_id, salary, str(from_date), str(to_date)))
            from_date = to_date
            salary += np.random.choice(range(-100, 1000, 50))

        to_date = leave_date
        salaries_table.append((staf_id, salary, str(from_date), str(to_date)))

    else:
        leave_date = "NULL"
        from_date = hire_date

        for _ in range(number_of_promotions):
            to_date = fake.date_between(start_date=from_date)
            salaries_table.append((staf_id, salary, str(from_date), str(to_date)))
            from_date = to_date
            salary += np.random.choice(range(-100, 1000, 50))

        to_date = leave_date
        salaries_table.append((staf_id, salary, str(from_date), str(to_date)))

    address_list = fake.address().split('\n')
    address = address_list[0]

    city_list = address_list[1].split(" ", 1)
    postal_code = city_list[0]
    city = city_list[-1]

    if address not in seen_address.keys():
        address_id += 1
        seen_address.update({address: address_id})
        staff_table.append((staf_id, first_name, last_name, str(birth_date), gender, address_id, str(hire_date), str(leave_date)))

        if city not in seen_city.keys():
            city_id += 1
            seen_city.update({city: city_id})
            address_table.append((address_id, address, city_id, postal_code))
            city_table.append((city_id, city, 'Poland'))

        else:
            address_table.append((address_id, address, seen_city[city], postal_code))

    else:
        staff_table.append((staf_id, first_name, last_name, str(birth_date), gender, seen_address[address], str(hire_date), str(leave_date)))

# customers/address/city table
customers_table = []
number_of_customers = 0

while number_of_customers < 900:
    number_of_customers = int(np.random.normal(1000, 5))

for customer_id in range(1, number_of_customers + 1):
    gender = np.random.rand()

    if gender <= 0.517:
        first_name = fake.first_name_female()
        last_name = fake.last_name_female()
        gender = "F"

    else:
        first_name = fake.first_name_male()
        last_name = fake.last_name_male()
        gender = "M"

    birth_date = str(fake.date_of_birth(minimum_age=18, maximum_age=80))
    phone = fake.phone_number()

    address_list = fake.address().split('\n')
    address = address_list[0]

    city_list = address_list[1].split(" ", 1)
    postal_code = city_list[0]
    city = city_list[-1]

    if address not in seen_address.keys():
        address_id += 1
        seen_address.update({address: address_id})
        customers_table.append((customer_id, first_name, last_name, birth_date, gender, address_id, phone))

        if city not in seen_city.keys():
            city_id += 1
            seen_city.update({city: city_id})
            address_table.append((address_id, address, city_id, postal_code))
            city_table.append((city_id, city, 'Poland'))

        else:
            address_table.append((address_id, address, seen_city[city], postal_code))

    else:
        customers_table.append((customer_id, first_name, last_name, birth_date, gender, seen_address[address], phone))

# motorcycles part
motorcycles = []
motorcycles.append({"Year": "2023", "Make": "Suzuki", "Model": "GSX-8S", "Category": "Motorcycle"})
motorcycles.append({"Year": "2010", "Make": "Honda", "Model": "Super Club", "Category": "Motorcycle"})
motorcycles.append({"Year": "2015", "Make": "Honda", "Model": "Super Club", "Category": "Motorcycle"})
motorcycles.append({"Year": "2019", "Make": "Honda", "Model": "SH 150i", "Category": "Motorcycle"})
motorcycles.append({"Year": "2016", "Make": "Kawasaki", "Model": "W800 Street", "Category": "Motorcycle"})
motorcycles.append({"Year": "2018", "Make": "Kawasaki", "Model": "KLX 300R", "Category": "Motorcycle"})
motorcycles.append({"Year": "2015", "Make": "Kawasaki", "Model": "KLX 300R", "Category": "Motorcycle"})
motorcycles.append({"Year": "2020", "Make": "Yamaha", "Model": "YZ450FX", "Category": "Motorcycle"})
motorcycles.append({"Year": "2005", "Make": "Yamaha", "Model": "WR250F", "Category": "Motorcycle"})
motorcycles.append({"Year": "2018", "Make": "Honda", "Model": "CRF1100L Africa Twin", "Category": "Motorcycle"})
motorcycles.append({"Year": "2021", "Make": "KTM", "Model": "125 Duke", "Category": "Motorcycle"})
motorcycles.append({"Year": "2017", "Make": "KTM", "Model": "RC 390", "Category": "Motorcycle"})
motorcycles.append({"Year": "2015", "Make": "Suzuki", "Model": "Gixxer 250", "Category": "Motorcycle"})
motorcycles.append({"Year": "2017", "Make": "Bajaj", "Model": "Pulsar 150", "Category": "Motorcycle"})
motorcycles.append({"Year": "2020", "Make": "Yamaha", "Model": "MT-07", "Category": "Motorcycle"})

vehicles.extend(motorcycles)

# vehicles/make/model table
vehicles_table = []
vehicle_id = 0

make_table = []
seen_make = {}
make_id = 0

model_table = []
seen_model = {}
model_id = 0

motorcycles_to_buy = []

for customer_id in range(1, number_of_customers + 1):
    number_of_vehicles = np.random.choice([1, 2, 3], p=[0.9, 0.08, 0.02])

    for _ in range(1, number_of_vehicles + 1):
        vehicle_id += 1
        vehicle_list = np.random.choice(vehicles)

        production_year = vehicle_list["Year"]
        make = vehicle_list["Make"]
        model = vehicle_list["Model"]
        category = vehicle_list["Category"]

        if category == "Motorcycle":
            motorcycles_to_buy.append(vehicle_id)

        if model not in seen_model.keys():
            model_id += 1
            seen_model.update({model: model_id})
            model_table.append((model_id, model))

        if make not in seen_make.keys():
            make_id += 1
            seen_make.update({make: make_id})
            make_table.append((make_id, make))

        vehicles_table.append((vehicle_id, seen_model[model], seen_make[make], customer_id, production_year, category))

#vehicle_purchace/vehicle_sale table
cars_to_buy = sorted(np.random.choice(range(1, vehicle_id + 1), vehicle_id // 10, replace=False))
vehicles_to_buy = [id for id in range(1, vehicle_id + 1) if id in cars_to_buy or id in motorcycles_to_buy]
vehicles_to_repair = [id for id in range(1, vehicle_id + 1) if id not in vehicles_to_buy]

vehicle_purchace_table = []
vehicle_sale_table = []

for vehicle_id in vehicles_to_buy:
    purchace_date = fake.date_between(start_date=datetime.date(2020, 1, 1))
    price = np.random.choice(range(10_000, 250_000, 1_000))
    vehicle_purchace_table.append((vehicle_id, str(purchace_date), price))

    sale = np.random.rand()

    if sale <= 0.9:
        sale_date = fake.date_between(start_date=purchace_date)
        price += np.random.choice(range(-1_500, 10_000, 500))
        vehicle_sale_table.append((vehicle_id, sale_date, price))

#repairs/parts/inventory table

#parts:

parts_part_id = []
parts_part_cost = [60,60,200,100,80,50,50,100,120,200,150,80,80,50,400,140,100,30,50,70,50,50,70]
parts_name= ['shock absorber front', "shock absorber rear", "spring front", "spring rear", "swingarm",  "stabilizer link", 'tie rod', "wheel bearing front", "wheel bearing rear",
                   "disc front", "disc rear", "pads front", "pads rear", "cables", "caliper",'tire',"brake fluid", 'radiator fluid', 'engine oil', 'gear oil', 'oil filter', 'air filter', 'fuel filter']
parts_part_type = ["S","S","S","S","S","S","S","S","S","B","B","B","B","B","B","T","F","F","F","F","F","F","F"]
for i in range(len(parts_part_type)):
    parts_part_id.append(i+1)


#inventory:

inventory_part_id = parts_part_id
inventory_quantity = []
for i in range(len(inventory_part_id)):
    inventory_quantity.append(np.random.normal(50,10))


#mamy duży warsztat - zmniejszyłbym liczbę pracowników do 30/40 mam rozpisane wszystkie stanowiska jakby co - więc najlepiej, żeby zajmował się naprawami szybkimi
#zawieszenie, hamulce, opony. I teraz tak:
#dla uproszczenie przyjmujemy, że każda część pasuje do każdego samochodu. Wiemy, że nie jest to zgodne z prawdą do końca, ale byśmy się pochlastali. To samo z rodzajami oleju


#repairs:

repair_type = ['suspension', 'brake', 'tires', 'fluids']
suspension_parts = ['shock absorber front', "shock absorber rear", "spring front", "spring rear", "swingarm", "stabilizer link", "tie rod", "wheel bearing front", "wheel bearing rear"]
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
fluids_parts = ["brake fluid", 'radiator fluid', 'engine oil', 'gear oil', 'oil filter', 'air filter', 'fuel filter']
fluids_parts_prob = [0.1, 0.1, 0.1, 0.1, 0.2, 0.2, 0.2]
tire_exchange_cost = [140, 200] # za wszystkie 4 koła
repair_id = [0]
staff_id = []
vehicle_id = []
part_id = []
repair_time = []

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

def simulate_repair():
    p = np.random.random()
    if p <0.8:
        repair_type = np.random.choice(["S","T","B","F"],1, p = [0.3,0.2,0.2,0.3])
    elif p <0.99:
        repair_type = np.random.choice(["S",'T',"B","F"],2, replace=False, p = [0.3,0.2,0.2,0.3])
    else:
        repair_type = np.random.choice(["S",'T',"B","F"],3, replace=False, p = [0.3,0.2,0.2,0.3])
    if "S" in repair_type:
        prob = np.random.random()
        if prob < 0.15:
            staff = np.random.choice(np.arange(1, number_of_staff + 1))
            vehicle = np.random.choice(vehicles_to_repair)
            time = np.random.choice(repair_time_to_choose_without_holidays)
            part = np.random.choice(suspension_parts, 3, replace=False, p = suspension_parts_prob)
            for i in range(3):
                repair_id.append(repair_id[-1] + 1)
                repair_time.append(time)
                part_id.append(parts_name.index(part[i])+1)
                staff_id.append(staff)
                vehicle_id.append(vehicle)

        elif prob < 0.35:
                staff = np.random.choice(np.arange(1, number_of_staff + 1))
                vehicle = np.random.choice(vehicles_to_repair)
                time = np.random.choice(repair_time_to_choose_without_holidays)
                part = np.random.choice(suspension_parts,2,replace=False, p = suspension_parts_prob)
                for i in range(2):
                    repair_id.append(repair_id[-1] + 1)
                    repair_time.append(time)
                    part_id.append(parts_name.index(part[i])+1)
                    staff_id.append(staff)
                    vehicle_id.append(vehicle)

        else:
            repair_id.append(repair_id[-1] + 1)
            repair_time.append(np.random.choice(repair_time_to_choose_without_holidays))
            part = np.random.choice(suspension_parts,p=suspension_parts_prob)
            part_id.append(parts_name.index(part)+1)
            staff_id.append(np.random.choice(np.arange(1, number_of_staff + 1)))
            vehicle_id.append(np.random.choice(vehicles_to_repair))

            


    if "B" in repair_type:
        prob = np.random.random()
        if prob < 0.15:
            staff = np.random.choice(np.arange(1, number_of_staff + 1))
            vehicle = np.random.choice(vehicles_to_repair)
            time = np.random.choice(repair_time_to_choose_without_holidays)
            part = np.random.choice(brakes_parts,2,replace=False,p=brakes_parts_prob)
            for i in range(2):
                repair_id.append(repair_id[-1] + 1)
                repair_time.append(time)
                part_id.append(parts_name.index(part[i])+1)
                staff_id.append(staff)
                vehicle_id.append(vehicle)

            repair_id.append(repair_id[-1] + 1)
            repair_time.append(time)
            part = "brake fluid"
            part_id.append(parts_name.index(part)+1)
            staff_id.append(staff)
            vehicle_id.append(vehicle)
        else:
            staff = np.random.choice(np.arange(1, number_of_staff + 1))
            vehicle = np.random.choice(vehicles_to_repair)
            time = np.random.choice(repair_time_to_choose_without_holidays)
            repair_id.append(repair_id[-1] + 1)
            repair_time.append(time)
            part = np.random.choice(brakes_parts,p=brakes_parts_prob)
            part_id.append(parts_name.index(part)+1)
            staff_id.append(staff)
            vehicle_id.append(vehicle)

            repair_id.append(repair_id[-1] + 1)
            repair_time.append(time)
            part = "brake fluid"
            part_id.append(parts_name.index(part)+1)
            staff_id.append(staff)
            vehicle_id.append(vehicle)
            

    if "T" in repair_type:
        prob = np.random.random()
        if prob < 0.8:
            staff = np.random.choice(np.arange(1, number_of_staff + 1))
            vehicle = np.random.choice(vehicles_to_repair)
            time = np.random.choice(repair_time_to_choose_without_holidays)
            for i in range(4):
                repair_id.append(repair_id[-1] + 1)
                repair_time.append(time)
                part = "tire"
                part_id.append(parts_name.index(part)+1)
                staff_id.append(staff)
                vehicle_id.append(vehicle)

        else:
            staff = np.random.choice(np.arange(1, number_of_staff + 1))
            vehicle = np.random.choice(vehicles_to_repair)
            time = np.random.choice(repair_time_to_choose_without_holidays)
            for i in range(2):
                repair_id.append(repair_id[-1] + 1)
                repair_time.append(time)
                part = "tire"
                part_id.append(parts_name.index(part)+1)
                staff_id.append(staff)
                vehicle_id.append(vehicle)
    if "F" in repair_type:
        prob = np.random.random()
        if prob < 0.5:
            staff = np.random.choice(np.arange(1, number_of_staff + 1))
            vehicle = np.random.choice(vehicles_to_repair)
            time = np.random.choice(repair_time_to_choose_without_holidays)
            part = np.random.choice(fluids_parts,2,replace=False,p=fluids_parts_prob)
            for i in range(2):
                repair_id.append(repair_id[-1] + 1)
                repair_time.append(time)
                part_id.append(parts_name.index(part[i])+1)
                staff_id.append(staff)
                vehicle_id.append(vehicle)
        else:
            staff = np.random.choice(np.arange(1, number_of_staff + 1))
            vehicle = np.random.choice(vehicles_to_repair)
            time = np.random.choice(repair_time_to_choose_without_holidays)
            repair_id.append(repair_id[-1] + 1)
            repair_time.append(time)
            part = np.random.choice(fluids_parts,p=fluids_parts_prob)
            part_id.append(parts_name.index(part)+1)
            staff_id.append(staff)
            vehicle_id.append(vehicle)


#miejmy 2 pracowników od wymiany opon, 5 od ogólnych napraw, 2 od olejów. Niech wszyscy będą zatrudnieni przed 2020 to będzie łatwo xD
#jako że przedział czasowy jest spory to nie musimy się zajmować tym, że 1 pracownik będzie pracował nad kilkunastoma rzeczami na raz

for i in range(np.random.randint(0,500)):
    simulate_repair()

repair_id.pop(0)


#repair_payment

payment_date = repair_time #to nie wiem czy ew. nie zmienić

amount = []
for i in range(len(repair_id)):
    amount.append(parts_part_cost[part_id[i]-1]+50)
print("wygenerowano")
print(vehicles_table[1])
con = mysql.connector.connect(
    host = "giniewicz.it",
    user = "team17",
    password = "te@m24it",
    database = "team17"
)

mycursor = con.cursor()

mycursor.execute("""DELETE FROM inventory""")
mycursor.execute("""DELETE FROM repair_payment""")
mycursor.execute("""DELETE FROM salaries""")
mycursor.execute("""DELETE FROM vehicle_purchace""")
mycursor.execute("""DELETE FROM vehicle_sale""")
mycursor.execute("""DELETE FROM repairs""")
mycursor.execute("""DELETE FROM parts""")
mycursor.execute("""DELETE FROM vehicles""")
mycursor.execute("""DELETE FROM make""")
mycursor.execute("""DELETE FROM model""")
mycursor.execute("""DELETE FROM customers""")
mycursor.execute("""DELETE FROM staff""")
mycursor.execute("""DELETE FROM address""")
mycursor.execute("""DELETE FROM city""")
con.commit()

print("Wyczyszczono tabele")
for i in range(len(parts_name)):
    mycursor.execute("""INSERT INTO parts (part_id, name, part_cost) VALUES (%s, %s, %s)""",
                     (int(parts_part_id[i]), str(parts_name[i]), int(parts_part_cost[i])))
con.commit()
print("parts")
for i in range(len(parts_name)):
    mycursor.execute("""INSERT INTO inventory (part_id, quantity) VALUES (%s, %s)""",
                     (int(inventory_part_id[i]), int(inventory_quantity[i])))
con.commit()
print("inventory")
for i in range(len(make_table)):
    mycursor.execute("""INSERT INTO make (make_id, make) VALUES (%s, %s)""",
                     (int(make_table[i][0]), str(make_table[i][1])))
con.commit()
print("make")
for i in range(len(city_table)):
   mycursor.execute("""INSERT INTO city (city_id, city, country) VALUES (%s, %s, %s)""",
                    (int(city_table[i][0]), str(city_table[i][1]), str(city_table[i][2])))
con.commit()
print("city")
for i in range(len(model_table)):
    mycursor.execute("""INSERT INTO model (model_id, model) VALUES (%s, %s)""",
                     (int(model_table[i][0]), str(model_table[i][1])))
con.commit()
print("model")
for i in range(len(address_table)):
   mycursor.execute("""INSERT INTO address (address_id, address, city_id, postal_code) VALUES (%s, %s, %s, %s)""", 
                    (int(address_table[i][0]), str(address_table[i][1]), int(address_table[i][2]), str(address_table[i][3])))
con.commit()
print("address")
for i in range(len(customers_table)):
    mycursor.execute("""INSERT INTO customers (customer_id, first_name, last_name, birth_date, gender, address_id, phone) VALUES (%s, %s, %s, %s, %s, %s, %s)""",
                     (int(customers_table[i][0]), str(customers_table[i][1]), str(customers_table[i][2]), str(customers_table[i][3]), str(customers_table[i][4]), int(customers_table[i][5]), str(customers_table[i][6])))
con.commit()
print("customers")
for i in range(len(vehicles_table)):
    mycursor.execute("""INSERT INTO vehicles (vehicle_id, model_id, make_id, customer_id, production_year, category) VALUES (%s, %s, %s, %s, %s, %s)""",
                     (int(vehicles_table[i][0]), int(vehicles_table[i][1]), int(vehicles_table[i][2]), str(vehicles_table[i][3]), int(vehicles_table[i][4]), str(vehicles_table[i][5])))
con.commit()
print("vechicles")
for i in range(len(staff_table)):
   mycursor.execute("""INSERT INTO staff (staff_id, first_name, last_name, birth_date, gender, address_id,hire_date,leave_date) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)""",
                    (int(staff_table[i][0]), str(staff_table[i][1]), str(staff_table[i][2]), str(staff_table[i][3]), str(staff_table[i][4]), int(staff_table[i][5]), str(staff_table[i][6]), None if str(staff_table[i][7])=="NULL" else str(staff_table[i][7])))
con.commit()
print("staff")
for i in range(len(repair_id)):
    mycursor.execute("""INSERT INTO repairs (repair_id, staff_id, vehicle_id, part_id, repair_time) VALUES (%s,%s,%s,%s,%s)""",
                     (int(repair_id[i]), int(staff_id[i]), int(vehicle_id[i]), int(part_id[i]), str(repair_time[i])))
con.commit()
print("repairs")
for i in range(len(repair_id)):
    mycursor.execute("""INSERT INTO repair_payment (payment_id,repair_id, amount, payment_date) VALUES (%s, %s, %s, %s)""",
                     (int(repair_id[i]), int(repair_id[i]), int(amount[i]), str(payment_date[i])))
con.commit()
print("payment")
for i in range(len(salaries_table)):
    mycursor.execute("""INSERT INTO salaries (staff_id, salary, from_date, to_date) VALUES (%s, %s, %s, %s)""",
                     (int(salaries_table[i][0]), int(salaries_table[i][1]), str(salaries_table[i][2]), None if str(salaries_table[i][3]) == "NULL" else str(salaries_table[i][3])))
con.commit()
print("salaries")
for i in range(len(vehicle_purchace_table)):
    mycursor.execute("""INSERT INTO vehicle_purchace (vehicle_id, purchace_date, price) VALUES (%s, %s, %s)""",
                     (int(vehicle_purchace_table[i][0]), str(vehicle_purchace_table[i][1]), int(vehicle_purchace_table[i][2])))
con.commit()
print("purchase")
for i in range(len(vehicle_sale_table)):
    mycursor.execute("""INSERT INTO vehicle_sale (vehicle_id, sale_date, price) VALUES (%s,%s,%s)""",
                     (int(vehicle_sale_table[i][0]), str(vehicle_sale_table[i][1]), int(vehicle_sale_table[i][2])))
con.commit()
print("sale")

mycursor.close()
con.close()
print("finished")