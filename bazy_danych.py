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

    fired = np.random.rand()
    if fired <= 0.1:
        leave_date = fake.date_between(start_date=hire_date)

    else:
        leave_date = "NULL"

    salary = 5000 + np.random.choice([-300, -200, -100, -50, 50, 100, 200, 300, 400])
    number_of_promotions = np.random.choice([1, 2, 3], p=[0.7, 0.2, 0.1])

    from_date = hire_date
    to_date = leave_date
    salaries_table.append((staf_id, salary, from_date, to_date))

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

# vehicles/make/model table
vehicles_table = []
vehicle_id = 0

make_table = []
seen_make = {}
make_id = 0

model_table = []
seen_model = {}
model_id = 0

for customer_id in range(1, number_of_customers + 1):
    number_of_vehicles = np.random.choice([1, 2, 3], p=[0.9, 0.08, 0.02])

    for _ in range(1, number_of_vehicles + 1):
        vehicle_id += 1
        vehicle_list = np.random.choice(vehicles)

        production_year = vehicle_list["Year"]
        make = vehicle_list["Make"]
        model = vehicle_list["Model"]

        if model not in seen_model.keys():
            model_id += 1
            seen_model.update({model: model_id})
            model_table.append((model_id, model))

        if make not in seen_make.keys():
            make_id += 1
            seen_make.update({make: make_id})
            make_table.append((make_id, make))

        vehicles_table.append((vehicle_id, seen_model[model], seen_make[make], customer_id, production_year))

#vehicle_purchace/vehicle_sale table
vehicles_to_buy = sorted(np.random.choice(range(1, vehicle_id + 1), vehicle_id // 10, replace=False))

vehicle_purchace_table = []
vehicle_sale_table = []

for vehicle_id in vehicles_to_buy:
    purchace_date = fake.date_between(start_date=datetime.date(2020, 1, 1))
    price=0
    vehicle_purchace_table.append((vehicle_id, str(purchace_date), price))

    sale = np.random.rand()

    if sale <= 0.9:
        sale_date = fake.date_between(start_date=purchace_date)
        price += 0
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
            staff = np.random.choice(np.arange(1,100))
            vehicle = np.random.choice(np.arange(1,100))
            time = np.random.choice(repair_time_to_choose_without_holidays)
            part = np.random.choice(suspension_parts,3,replace=False, p = suspension_parts_prob)
            for i in range(3):
                repair_id.append(repair_id[-1] + 1)
                repair_time.append(time)
                part_id.append(parts_name.index(part[i]))
                staff_id.append(staff)
                vehicle_id.append(vehicle)

        elif prob < 0.35:
                staff = np.random.choice(np.arange(1,100))
                vehicle = np.random.choice(np.arange(1,100))
                time = np.random.choice(repair_time_to_choose_without_holidays)
                part = np.random.choice(suspension_parts,2,replace=False, p = suspension_parts_prob)
                for i in range(2):
                    repair_id.append(repair_id[-1] + 1)
                    repair_time.append(time)
                    part_id.append(parts_name.index(part[i]))
                    staff_id.append(staff)
                    vehicle_id.append(vehicle)

        else:
            repair_id.append(repair_id[-1] + 1)
            repair_time.append(np.random.choice(repair_time_to_choose_without_holidays))
            part = np.random.choice(suspension_parts,p=suspension_parts_prob)
            part_id.append(parts_name.index(part))
            staff_id.append(np.random.choice(np.arange(1,100)))
            vehicle_id.append(np.random.choice(np.arange(1,100)))

            


    if "B" in repair_type:
        prob = np.random.random()
        if prob < 0.15:
            staff = np.random.choice(np.arange(1,100))
            vehicle = np.random.choice(np.arange(1,100))
            time = np.random.choice(repair_time_to_choose_without_holidays)
            part = np.random.choice(brakes_parts,2,replace=False,p=brakes_parts_prob)
            for i in range(2):
                repair_id.append(repair_id[-1] + 1)
                repair_time.append(time)
                part_id.append(parts_name.index(part[i]))
                staff_id.append(staff)
                vehicle_id.append(vehicle)

            repair_id.append(repair_id[-1] + 1)
            repair_time.append(time)
            part = "brake fluid"
            part_id.append(parts_name.index(part))
            staff_id.append(staff)
            vehicle_id.append(vehicle)
        else:
            staff = np.random.choice(np.arange(1,100))
            vehicle = np.random.choice(np.arange(1,100))
            time = np.random.choice(repair_time_to_choose_without_holidays)
            repair_id.append(repair_id[-1] + 1)
            repair_time.append(time)
            part = np.random.choice(brakes_parts,p=brakes_parts_prob)
            part_id.append(parts_name.index(part))
            staff_id.append(staff)
            vehicle_id.append(vehicle)

            repair_id.append(repair_id[-1] + 1)
            repair_time.append(time)
            part = "brake fluid"
            part_id.append(parts_name.index(part))
            staff_id.append(staff)
            vehicle_id.append(vehicle)
            

    if "T" in repair_type:
        prob = np.random.random()
        if prob < 0.8:
            staff = np.random.choice(np.arange(1,100))
            vehicle = np.random.choice(np.arange(1,100))
            time = np.random.choice(repair_time_to_choose_without_holidays)
            for i in range(4):
                repair_id.append(repair_id[-1] + 1)
                repair_time.append(time)
                part = "tire"
                part_id.append(parts_name.index(part))
                staff_id.append(staff)
                vehicle_id.append(vehicle)

        else:
            staff = np.random.choice(np.arange(1,100))
            vehicle = np.random.choice(np.arange(1,100))
            time = np.random.choice(repair_time_to_choose_without_holidays)
            for i in range(2):
                repair_id.append(repair_id[-1] + 1)
                repair_time.append(time)
                part = "tire"
                part_id.append(parts_name.index(part))
                staff_id.append(staff)
                vehicle_id.append(vehicle)
    if "F" in repair_type:
        prob = np.random.random()
        if prob < 0.5:
            staff = np.random.choice(np.arange(1,100))
            vehicle = np.random.choice(np.arange(1,100))
            time = np.random.choice(repair_time_to_choose_without_holidays)
            part = np.random.choice(fluids_parts,2,replace=False,p=fluids_parts_prob)
            for i in range(2):
                repair_id.append(repair_id[-1] + 1)
                repair_time.append(time)
                part_id.append(parts_name.index(part[i]))
                staff_id.append(staff)
                vehicle_id.append(vehicle)
        else:
            staff = np.random.choice(np.arange(1,100))
            vehicle = np.random.choice(np.arange(1,100))
            time = np.random.choice(repair_time_to_choose_without_holidays)
            repair_id.append(repair_id[-1] + 1)
            repair_time.append(time)
            part = np.random.choice(fluids_parts,p=fluids_parts_prob)
            part_id.append(parts_name.index(part))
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
    amount.append(part_id[i]+50)

con = mysql.connector.connect(
    host = "giniewicz.it",
    user = "team17",
    password = "te@m24it",
    database = "team17"
)

if(con):
    print("połączenie udane")
else:
    print("połączenie nieudane")
mycursor = con.cursor()

mycursor.execute(
    """CREATE TABLE address
(
  address_id  INT          NOT NULL AUTO_INCREMENT,
  address     VARCHAR(45)  NULL    ,
  district    VARCHAR(20)  NULL    ,
  city_id     INT          NOT NULL,
  postal_code VARCHAR(10)  NULL    ,
  PRIMARY KEY (address_id)
);

ALTER TABLE address
  ADD CONSTRAINT UQ_address_id UNIQUE (address_id);

CREATE TABLE city
(
  city_id INT         NOT NULL AUTO_INCREMENT,
  city    VARCHAR(45) NULL    ,
  country VARCHAR(45) NULL    ,
  PRIMARY KEY (city_id)
);

ALTER TABLE city
  ADD CONSTRAINT UQ_city_id UNIQUE (city_id);

CREATE TABLE customers
(
  customer_id INT         NOT NULL AUTO_INCREMENT,
  first_name  VARCHAR(14) NULL    ,
  last_name   VARCHAR(16) NULL    ,
  birth_date  DATE        NULL    ,
  gender      ENUM(1)     NOT NULL,
  address_id  INT         NOT NULL,
  phone       VARCHAR     NULL    ,
  PRIMARY KEY (customer_id)
);

ALTER TABLE customers
  ADD CONSTRAINT UQ_customer_id UNIQUE (customer_id);

ALTER TABLE customers
  ADD CONSTRAINT UQ_phone UNIQUE (phone);

CREATE TABLE inventory
(
  part_id  INT NOT NULL,
  quantity INT NOT NULL DEFAULT 0,
  PRIMARY KEY (part_id)
);

ALTER TABLE inventory
  ADD CONSTRAINT UQ_part_id UNIQUE (part_id);

CREATE TABLE make
(
  make_id INT         NOT NULL AUTO_INCREMENT,
  make    VARCHAR(45) NULL    ,
  PRIMARY KEY (make_id)
);

ALTER TABLE make
  ADD CONSTRAINT UQ_make_id UNIQUE (make_id);

CREATE TABLE model
(
  model_id INT         NOT NULL AUTO_INCREMENT,
  model    VARCHAR(45) NULL    ,
  PRIMARY KEY (model_id)
);

ALTER TABLE model
  ADD CONSTRAINT UQ_model_id UNIQUE (model_id);

CREATE TABLE parts
(
  part_id   INT         NOT NULL AUTO_INCREMENT,
  name      VARCHAR(45) NULL    ,
  part_cost DECIMAL     NULL    ,
  PRIMARY KEY (part_id)
);

ALTER TABLE parts
  ADD CONSTRAINT UQ_part_id UNIQUE (part_id);

CREATE TABLE repair_payment
(
  repair_id    INT     NOT NULL,
  amount       DECIMAL NULL    ,
  payment_date DATE    NULL    ,
  PRIMARY KEY (repair_id)
);

ALTER TABLE repair_payment
  ADD CONSTRAINT UQ_repair_id UNIQUE (repair_id);

CREATE TABLE repairs
(
  repair_id   INT NOT NULL AUTO_INCREMENT,
  staff_id    INT NOT NULL,
  vehicle_id  INT NOT NULL,
  part_id     INT NOT NULL,
  repair_time     NULL    ,
  PRIMARY KEY (repair_id)
);

ALTER TABLE repairs
  ADD CONSTRAINT UQ_repair_id UNIQUE (repair_id);

CREATE TABLE salaries
(
  staff_id  INT  NOT NULL,
  salary    INT  NULL    ,
  from_date DATE NULL    ,
  to_date   DATE NULL    ,
  PRIMARY KEY (staff_id)
);

ALTER TABLE salaries
  ADD CONSTRAINT UQ_staff_id UNIQUE (staff_id);

CREATE TABLE staff
(
  staff_id   INT         NOT NULL AUTO_INCREMENT,
  first_name VARCHAR(14) NULL    ,
  last_name  VARCHAR(16) NULL    ,
  birth_date DATE        NULL    ,
  gender     ENUM(1)     NOT NULL,
  address_id INT         NOT NULL,
  hire_date  DATE        NOT NULL,
  leave_date DATE        NULL    ,
  PRIMARY KEY (staff_id)
);

ALTER TABLE staff
  ADD CONSTRAINT UQ_staff_id UNIQUE (staff_id);

CREATE TABLE vehicle_purchace
(
  vehicle_id    INT     NOT NULL,
  purchace_date DATE    NOT NULL,
  price         DECIMAL NOT NULL,
  PRIMARY KEY (vehicle_id)
);

ALTER TABLE vehicle_purchace
  ADD CONSTRAINT UQ_vehicle_id UNIQUE (vehicle_id);

CREATE TABLE vehicle_sale
(
  vehicle_id INT     NOT NULL,
  sale_date  DATE    NOT NULL,
  price      DECIMAL NOT NULL,
  PRIMARY KEY (vehicle_id)
);

ALTER TABLE vehicle_sale
  ADD CONSTRAINT UQ_vehicle_id UNIQUE (vehicle_id);

CREATE TABLE vehicles
(
  vehicle_id      INT  NOT NULL AUTO_INCREMENT,
  model_id        INT  NOT NULL,
  make_id         INT  NOT NULL,
  customer_id     INT  NOT NULL,
  production_year DATE NULL    ,
  PRIMARY KEY (vehicle_id)
);

ALTER TABLE vehicles
  ADD CONSTRAINT UQ_vehicle_id UNIQUE (vehicle_id);

ALTER TABLE inventory
  ADD CONSTRAINT FK_parts_TO_inventory
    FOREIGN KEY (part_id)
    REFERENCES parts (part_id);

ALTER TABLE vehicles
  ADD CONSTRAINT FK_model_TO_vehicles
    FOREIGN KEY (model_id)
    REFERENCES model (model_id);

ALTER TABLE vehicles
  ADD CONSTRAINT FK_make_TO_vehicles
    FOREIGN KEY (make_id)
    REFERENCES make (make_id);

ALTER TABLE repairs
  ADD CONSTRAINT FK_vehicles_TO_repairs
    FOREIGN KEY (vehicle_id)
    REFERENCES vehicles (vehicle_id);

ALTER TABLE repairs
  ADD CONSTRAINT FK_parts_TO_repairs
    FOREIGN KEY (part_id)
    REFERENCES parts (part_id);

ALTER TABLE salaries
  ADD CONSTRAINT FK_staff_TO_salaries
    FOREIGN KEY (staff_id)
    REFERENCES staff (staff_id);

ALTER TABLE repairs
  ADD CONSTRAINT FK_staff_TO_repairs
    FOREIGN KEY (staff_id)
    REFERENCES staff (staff_id);

ALTER TABLE vehicle_purchace
  ADD CONSTRAINT FK_vehicles_TO_vehicle_purchace
    FOREIGN KEY (vehicle_id)
    REFERENCES vehicles (vehicle_id);

ALTER TABLE address
  ADD CONSTRAINT FK_city_TO_address
    FOREIGN KEY (city_id)
    REFERENCES city (city_id);

ALTER TABLE customers
  ADD CONSTRAINT FK_address_TO_customers
    FOREIGN KEY (address_id)
    REFERENCES address (address_id);

ALTER TABLE staff
  ADD CONSTRAINT FK_address_TO_staff
    FOREIGN KEY (address_id)
    REFERENCES address (address_id);

ALTER TABLE vehicle_sale
  ADD CONSTRAINT FK_vehicles_TO_vehicle_sale
    FOREIGN KEY (vehicle_id)
    REFERENCES vehicles (vehicle_id);

ALTER TABLE vehicles
  ADD CONSTRAINT FK_customers_TO_vehicles
    FOREIGN KEY (customer_id)
    REFERENCES customers (customer_id);

ALTER TABLE repair_payment
  ADD CONSTRAINT FK_repairs_TO_repair_payment
    FOREIGN KEY (repair_id)
    REFERENCES repairs (repair_id);""", multi=True
)

mycursor.close()
con.close()
