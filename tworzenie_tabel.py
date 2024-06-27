import mysql.connector

con = mysql.connector.connect(
    host = "giniewicz.it",
    user = "team17",
    password = "te@m24it",
    database = "team17"
)

mycursor = con.cursor()

mycursor.execute(
    """DROP TABLE IF EXISTS inventory, 
                            repair_payment,
                            salaries,
                            vehicle_purchace,
                            vehicle_sale,
                            repairs,
                            parts,
                            vehicles,
                            make,
                            model,
                            customers,
                            staff,
                            address,
                            city;""")

mycursor.execute(
    """CREATE TABLE IF NOT EXISTS address
(
  address_id  INT          NOT NULL AUTO_INCREMENT,
  address     VARCHAR(45)  NULL    ,
  city_id     INT          NOT NULL,
  postal_code VARCHAR(10)  NULL    ,
  PRIMARY KEY (address_id)
);""")

mycursor.execute(
    """CREATE TABLE IF NOT EXISTS city
(
  city_id INT         NOT NULL AUTO_INCREMENT,
  city    VARCHAR(45) NULL    ,
  country VARCHAR(45) NULL    ,
  PRIMARY KEY (city_id)
);""")

# do poprawy gender
mycursor.execute(
    """CREATE TABLE IF NOT EXISTS customers
(
  customer_id INT         NOT NULL AUTO_INCREMENT,
  first_name  VARCHAR(14) NULL    ,
  last_name   VARCHAR(16) NULL    ,
  birth_date  DATE        NULL    ,
  gender      CHAR        NOT NULL,
  address_id  INT         NOT NULL,
  phone       VARCHAR(16) NULL    ,
  PRIMARY KEY (customer_id)
);""")

mycursor.execute(
    """CREATE TABLE IF NOT EXISTS inventory
(
  inventory_id INT NOT NULL AUTO_INCREMENT, 
  part_id      INT NOT NULL,
  quantity     INT NOT NULL DEFAULT 0,
  PRIMARY KEY (inventory_id)
);""")

mycursor.execute(
    """CREATE TABLE IF NOT EXISTS make
(
  make_id INT         NOT NULL AUTO_INCREMENT,
  make    VARCHAR(45) NULL    ,
  PRIMARY KEY (make_id)
);""")

mycursor.execute(
    """CREATE TABLE IF NOT EXISTS model
(
  model_id INT         NOT NULL AUTO_INCREMENT,
  model    VARCHAR(45) NULL    ,
  PRIMARY KEY (model_id)
);""")

mycursor.execute(
    """CREATE TABLE IF NOT EXISTS parts
(
  part_id   INT         NOT NULL AUTO_INCREMENT,
  name      VARCHAR(45) NULL    ,
  part_cost DECIMAL     NULL    ,
  PRIMARY KEY (part_id)
);""")

mycursor.execute(
    """CREATE TABLE IF NOT EXISTS repair_payment
(
  payment_id   INT     NOT NULL,
  repair_id    INT     NOT NULL,
  amount       DECIMAL NULL    ,
  payment_date DATE    NULL    ,
  PRIMARY KEY (payment_id)
);""")

# do poprawy repair time
mycursor.execute(
    """CREATE TABLE IF NOT EXISTS repairs
(
  repair_id   INT  NOT NULL AUTO_INCREMENT,
  staff_id    INT  NOT NULL,
  vehicle_id  INT  NOT NULL,
  part_id     INT  NOT NULL,
  repair_time DATE NULL    ,
  PRIMARY KEY (repair_id)
);""")

mycursor.execute(
    """CREATE TABLE IF NOT EXISTS salaries
(
  salary_id INT  NOT NULL AUTO_INCREMENT,
  staff_id  INT  NOT NULL,
  salary    INT  NULL    ,
  from_date DATE NULL    ,
  to_date   DATE NULL    ,
  PRIMARY KEY (salary_id)
);""")

# do poprawy gender
mycursor.execute(
    """CREATE TABLE IF NOT EXISTS staff
(
  staff_id   INT         NOT NULL AUTO_INCREMENT,
  first_name VARCHAR(14) NULL    ,
  last_name  VARCHAR(16) NULL    ,
  birth_date DATE        NULL    ,
  gender     CHAR         NOT NULL,
  address_id INT         NOT NULL,
  hire_date  DATE        NOT NULL,
  leave_date DATE        NULL    ,
  PRIMARY KEY (staff_id)
);""")

mycursor.execute(
    """CREATE TABLE IF NOT EXISTS vehicle_purchace
(
  vehicle_id    INT     NOT NULL,
  purchace_date DATE    NOT NULL,
  price         DECIMAL NOT NULL,
  PRIMARY KEY (vehicle_id)
);""")

mycursor.execute(
    """CREATE TABLE IF NOT EXISTS vehicle_sale
(
  vehicle_id INT     NOT NULL,
  sale_date  DATE    NOT NULL,
  price      DECIMAL NOT NULL,
  PRIMARY KEY (vehicle_id)
);""")

mycursor.execute(
    """CREATE TABLE IF NOT EXISTS vehicles
(
  vehicle_id      INT         NOT NULL AUTO_INCREMENT,
  model_id        INT         NOT NULL,
  make_id         INT         NOT NULL,
  category        VARCHAR(45) NOT NULL,
  customer_id     INT         NOT NULL,
  production_year VARCHAR(4)  NULL    ,
  PRIMARY KEY (vehicle_id)
);""")

mycursor.execute(
    """ALTER TABLE inventory
  ADD CONSTRAINT FK_parts_TO_inventory
    FOREIGN KEY (part_id)
    REFERENCES parts (part_id);""")

mycursor.execute(
    """ALTER TABLE vehicles
  ADD CONSTRAINT FK_model_TO_vehicles
    FOREIGN KEY (model_id)
    REFERENCES model (model_id);""")

mycursor.execute(
    """ALTER TABLE vehicles
  ADD CONSTRAINT FK_make_TO_vehicles
    FOREIGN KEY (make_id)
    REFERENCES make (make_id);""")

mycursor.execute(
    """ALTER TABLE repairs
  ADD CONSTRAINT FK_vehicles_TO_repairs
    FOREIGN KEY (vehicle_id)
    REFERENCES vehicles (vehicle_id);""")

mycursor.execute(
    """ALTER TABLE repairs
  ADD CONSTRAINT FK_parts_TO_repairs
    FOREIGN KEY (part_id)
    REFERENCES parts (part_id);""")

mycursor.execute(
    """ALTER TABLE salaries
  ADD CONSTRAINT FK_staff_TO_salaries
    FOREIGN KEY (staff_id)
    REFERENCES staff (staff_id);""")

mycursor.execute(
    """ALTER TABLE repairs
  ADD CONSTRAINT FK_staff_TO_repairs
    FOREIGN KEY (staff_id)
    REFERENCES staff (staff_id);""")

mycursor.execute(
    """ALTER TABLE vehicle_purchace
  ADD CONSTRAINT FK_vehicles_TO_vehicle_purchace
    FOREIGN KEY (vehicle_id)
    REFERENCES vehicles (vehicle_id);""")

mycursor.execute(
    """ALTER TABLE address
  ADD CONSTRAINT FK_city_TO_address
    FOREIGN KEY (city_id)
    REFERENCES city (city_id);""")

mycursor.execute(
    """ALTER TABLE customers
  ADD CONSTRAINT FK_address_TO_customers
    FOREIGN KEY (address_id)
    REFERENCES address (address_id);""")

mycursor.execute(
    """ALTER TABLE staff
  ADD CONSTRAINT FK_address_TO_staff
    FOREIGN KEY (address_id)
    REFERENCES address (address_id);""")

mycursor.execute(
    """ALTER TABLE vehicle_sale
  ADD CONSTRAINT FK_vehicles_TO_vehicle_sale
    FOREIGN KEY (vehicle_id)
    REFERENCES vehicles (vehicle_id);""")

mycursor.execute(
    """ALTER TABLE vehicles
  ADD CONSTRAINT FK_customers_TO_vehicles
    FOREIGN KEY (customer_id)
    REFERENCES customers (customer_id);""")

mycursor.execute(
    """ALTER TABLE repair_payment
  ADD CONSTRAINT FK_repairs_TO_repair_payment
    FOREIGN KEY (repair_id)
    REFERENCES repairs (repair_id);""")

mycursor.close()
con.close()