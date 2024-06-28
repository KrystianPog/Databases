import numpy as np
import pandas as pd
import mysql.connector
import matplotlib.pyplot as plt
from fpdf import FPDF
from datetime import datetime, timedelta
import os


con = mysql.connector.connect(
    host = "giniewicz.it",
    user = "team17",
    password = "te@m24it",
    database = "team17"
)

mycursor = con.cursor()

mycursor.execute("""
SELECT 
    m.make,
    COUNT(v.vehicle_id) AS vehicle_count,
    ROUND(COUNT(v.vehicle_id) * 100.0 / (SELECT COUNT(*) FROM repairs),2) AS percentage
FROM 
    repairs r
LEFT JOIN 
    vehicles v ON r.vehicle_id = v.vehicle_id           
JOIN
    make m ON v.make_id = m.make_id
GROUP BY 
    m.make
ORDER BY 
    percentage DESC;
""")

result = mycursor.fetchall()

df1 = pd.DataFrame(result)


sizes = []
i=0
while df1[2][i]>2.5:
    sizes.append(df1[2][i])
    i+=1
sizes.append(sum(df1[2][i:-1]))
labels = list(df1[0][0:i])
labels.append("Inne")
fig, ax = plt.subplots(figsize=(6,6))

ax.pie(sizes, labels=labels,explode=[0.05 for i in range(len(sizes))])
ax.set_title("Odsetek naprawianych marek pojazdów")
fig.savefig("./img/piechart_make.png")

fig, ax = plt.subplots(figsize=(6,10))
ax.axis('tight')
ax.axis('off')
the_table = ax.table(cellText=df1.values,
                    rowLabels=df1.index + 1,
                    colLabels=["Marka", "Liczba napraw", "Procent"],
                    rowColours=['lightblue']*len(df1),
                    colColours=['lightblue']*len(df1.columns),
                    loc='center')
fig.savefig("./img/tabela1.png")
mycursor.execute("""
SELECT
    DATE_FORMAT(repair_time, '%Y-%m') AS repair_month,
    COUNT(*) AS repair_count
FROM
    repairs
GROUP BY
    DATE_FORMAT(repair_time, '%Y-%m');
""")
result = mycursor.fetchall()

df2 = pd.DataFrame(result)
fig, ax = plt.subplots(figsize=(15,6))

ax.bar(range(len(df2[0])),df2[1])
ax.set_xticks(range(len(df2[0])))
ax.set_xticklabels(df2[0], rotation=45, horizontalalignment='right')
ax.set_ylabel("Liczba napraw")
ax.set_title("Porównanie liczby napraw w miesiącu od 2020")
fig.savefig("./img/months_repairs.png")

width = 0.1
fig, ax = plt.subplots(figsize=(15,7))
ax.bar(np.arange(12)-0.3,df2[1][0:12],0.15)
ax.bar(np.arange(12)-0.15,df2[1][12:24],0.15)
ax.bar(np.arange(12),df2[1][24:36],0.15)
ax.bar(np.arange(12)+0.15,df2[1][36:48],0.15)
ax.bar(np.arange(len(df2[0])-48)+0.3,df2[1][48:],0.15)
ax.set_xticks(range(12))
ax.set_xticklabels(["styczeń","luty","marzec","kwiecień","maj","czerwiec","lipiec","sierpień","wrzesień","październik","listopad","grudzień"], rotation=45, horizontalalignment='right')
fig.legend(["2020","2021","2022","2023","2024"], loc="upper left",bbox_to_anchor=(0.85, 0.85))
ax.set_ylabel("Liczba napraw")
ax.set_title("Porównanie liczby napraw w danych miesiącach")
fig.savefig("./img/months_repairs_grouped.png")

mycursor.execute("""
SELECT
    parts.name,
    COUNT(repairs.part_id) as used_parts,
    SUM(amount)
FROM
    repairs
JOIN
    parts USING(part_id)
JOIN
    repair_payment USING(repair_id)
GROUP BY repairs.part_id
ORDER BY used_parts DESC;
""")
result = mycursor.fetchall()

parts = pd.DataFrame(result)

fig, ax = plt.subplots(figsize=(6,6))
ax.axis('tight')
ax.axis('off')
the_table = ax.table(cellText=parts.values,
                    rowLabels=parts.index + 1,
                    colLabels=["Część", "Liczba napraw", "Suma przychodów"],
                    rowColours=['lightblue']*len(parts),
                    colColours=['lightblue']*len(parts.columns),
                    loc='center')
fig.savefig("./img/tabela_parts.png")

mycursor.execute("""
SELECT
    DATE_FORMAT(repair_time, '%Y-%m') AS repair_month,
    SUM(amount)
FROM
    repairs
JOIN
    repair_payment USING (repair_id)
GROUP BY
    DATE_FORMAT(repair_time, '%Y-%m');
""")
result = mycursor.fetchall()

payment = pd.DataFrame(result)
fig, ax = plt.subplots(figsize=(15,6))

ax.bar(range(len(payment[0])),payment[1])
ax.set_xticks(range(len(payment[0])))
ax.set_xticklabels(payment[0], rotation=45, horizontalalignment='right')
ax.set_ylabel("Łączny przychód")
ax.set_title("Miesięczne przychody od 2020")
fig.savefig("./img/months_payment.png")

mycursor.execute("""
SELECT
    vehicle_sale.vehicle_id,
    vehicle_sale.price - vehicle_purchace.price as revenue,
    make,
    model,
    production_year,
    sale_date
FROM
    vehicle_sale
LEFT JOIN
    vehicle_purchace USING(vehicle_id)
JOIN
    vehicles USING(vehicle_id)
JOIN
    model USING(model_id)
JOIN
    make USING(make_id)
ORDER BY revenue DESC, sale_date DESC
LIMIT 10;
""")
result = mycursor.fetchall()

df3 = pd.DataFrame(result)

fig, ax = plt.subplots(figsize=(20,5))
ax.axis('tight')
ax.axis('off')
the_table = ax.table(cellText=df3.values,
                    rowLabels=df3.index + 1,
                    colLabels=["Id", "Zarobek", "Marka", "Model", "Rok produkcji","Data sprzedaży"],
                    rowColours=['lightblue']*len(df3),
                    colColours=['lightblue']*len(df3.columns),
                    loc='center',
                    colWidths=[0.05,0.1,0.1,0.3,0.1,0.1])
fig.savefig("./img/tabela2.png")

mycursor.execute("""
SELECT
    AVG(vehicle_sale.price - vehicle_purchace.price) as revenue,
    make
FROM
    vehicle_sale
LEFT JOIN
    vehicle_purchace USING(vehicle_id)
JOIN
    vehicles USING(vehicle_id)
JOIN
    make USING(make_id)
GROUP BY make
ORDER BY revenue DESC, make;
""")
result = mycursor.fetchall()
df4 = pd.DataFrame(result)

fig, ax = plt.subplots(figsize=(12,12))

ax.bar(range(len(df4[1])),df4[0])
ax.set_xticks(range(len(df4[1])))
ax.set_xticklabels(df4[1], rotation=90, horizontalalignment='center')
ax.set_ylabel("Zysk ze sprzdaży")
ax.set_title("Średni zysk ze sprzedaży z podziałem na marki")
fig.savefig("./img/make_revenue.png")

mycursor.execute("""
SELECT
    SUM(vehicle_sale.price - vehicle_purchace.price),
    COUNT(vehicle_sale.vehicle_id),
    MAX(vehicle_sale.price),
    MIN(vehicle_sale.price)
FROM
    vehicle_sale
LEFT JOIN
    vehicle_purchace USING(vehicle_id);
""")
result = pd.DataFrame(mycursor.fetchall())
total_revenue = result[0][0]
nb_sales = result[1][0]
max_sale = result[2][0]
min_sale = result[3][0]

mycursor.execute("""
SELECT
    repairs.staff_id,
    COUNT(repairs.staff_id) as nb_repairs, 
    CONCAT(staff.first_name," ", staff.last_name)
FROM
    repairs
RIGHT JOIN
    staff USING(staff_id)
GROUP BY
    repairs.staff_id
ORDER BY nb_repairs DESC;          
""")

result = mycursor.fetchall()
df5 = pd.DataFrame(result)

fig, ax = plt.subplots(figsize=(6,10))
ax.axis('tight')
ax.axis('off')
the_table = ax.table(cellText=df5.values,
                    rowLabels=df5.index + 1,
                    colLabels=["Id pracownika", "Liczba napraw", "Imię i Nazwisko"],
                    rowColours=['lightblue']*len(df5),
                    colColours=['lightblue']*len(df5.columns),
                    loc='center')
fig.savefig("./img/tabela3.png")

mycursor.execute("""
SELECT
    gender,
    COUNT(gender)
FROM
    staff
GROUP BY gender;          
""")
result = mycursor.fetchall()
df6 = pd.DataFrame(result)

fig, ax = plt.subplots(figsize=(6,6))
ax.pie(df6[1], labels=df6[0],autopct='%1.1f%%')
ax.set_title("Podział pracowników ze względu na płeć")
fig.savefig("./img/piechart_gender.png")

mycursor.close()
con.close()


#raport
WIDTH = 210
HEIGHT = 297

def create_title(day, pdf):
  pdf.set_font('Arial', '', 24)  
  pdf.ln(60)
  pdf.image("./img/car.png",5, -10, WIDTH/2.5)
  pdf.write(5, f"Pimp My Wheels Raport")
  pdf.ln(10)
  pdf.set_font('Arial', '', 16)
  pdf.write(4, f'{day}')
  pdf.ln(10)
  pdf.add_font('DejaVu', '', 'DejaVuSansCondensed.ttf', uni=True)
  pdf.set_font('DejaVu', '', 12)
  pdf.write(5,
"""Szanowni Członkowie Zarządu,

Przedstawiamy raport podsumowujący działalność warsztatu "Pimp My Wheels" od początku 2020 roku. Nasz warsztat specjalizuje się w modernizacji i tuningu pojazdów oraz w skupie i sprzedaży aut. Minione lata były okresem intensywnego rozwoju, co znalazło odzwierciedlenie w licznych zrealizowanych projektach i rosnącej satysfakcji klientów.

Raport zawiera szczegółową analizę danych dotyczących napraw, zakupu i sprzedaży samochodów, a także informacje dotyczące naszych pracowników. Dzięki zaangażowaniu naszego zespołu i wprowadzaniu innowacyjnych rozwiązań, udało nam się osiągnąć znaczące sukcesy i wzmocnić pozycję na rynku.
                  
Z wyrazami szacunku,
Igor Hołowacz,
Krystian Pogorzelski,
Michał Tokarski,
                  
Zespół Data Analytics "Pimp My Wheels" """)
  pdf.ln(5)

def create_analytics_report(day, filename="report.pdf"):
  pdf = FPDF() # A4 (210 by 297 mm)

  ''' First Page '''
  pdf.add_page()
  create_title(day, pdf)
  pdf.image("./img/Background.png",0,0)
  ''' Second Page '''
  pdf.add_page()
  pdf.image("./img/car.png",5, -20, WIDTH/4)
  pdf.ln(20)
  pdf.set_font('DejaVu', '', 20)
  pdf.write(5,"Analiza Napraw")
  pdf.ln(10)
  pdf.set_font('DejaVu', '', 14)
  pdf.write(5,"Podział na marki samochodu")
  pdf.image("./img/piechart_make.png",WIDTH/2 - 50,50,100,100)
  pdf.image("./img/tabela1.png", WIDTH/2 - 45, 140, 90,150)
  pdf.image("./img/Background.png",0,0)
  """Third Page"""
  pdf.add_page()
  pdf.image("./img/car.png",5, -20, WIDTH/4)
  pdf.ln(20)
  pdf.write(5,"Podział na miesiące")
  pdf.image("./img/months_repairs.png",WIDTH/2-112.5,50,225,90)
  pdf.image("./img/months_repairs_grouped.png",WIDTH/2-112.5,150,225,105)
  pdf.image("./img/Background.png",0,0)
  """Fourth Page"""
  pdf.add_page()
  pdf.image("./img/car.png",5, -20, WIDTH/4)
  pdf.ln(20)
  pdf.write(5,"Podział na części")
  pdf.image("./img/tabela_parts.png", WIDTH/2 - 60, 40, 120,120)
  pdf.image("./img/months_payment.png",WIDTH/2-112.5,150,225,90)
  pdf.ln(120)
  pdf.write(5,f"Łączne przychody: {sum(payment[1])} zł")
  pdf.image("./img/Background.png",0,0)
  """Fifth Page"""
  pdf.add_page()
  pdf.image("./img/car.png",5, -20, WIDTH/4)
  pdf.ln(20)
  pdf.set_font('DejaVu', '', 20)
  pdf.write(5,"Analiza sprzedaży")
  pdf.ln(10)
  pdf.set_font('DejaVu', '', 14)
  pdf.write(5,"10 samochodów z największym zyskiem ze sprzedaży, w przypadku takiego samego zarobku są posortowane od najnowszych sprzedaży.")
  pdf.image("./img/tabela2.png",WIDTH/2-155,55,300,75)
  pdf.ln(80)
  pdf.write(5,f"Łączny zarobek ze sprzedaży wyniósł: {total_revenue} zł")
  pdf.ln(10)
  pdf.write(5,f"Łącznie sprzedaży: {nb_sales}")
  pdf.ln(10)
  pdf.write(5,f"Najdroższa sprzedaż: {max_sale} zł")
  pdf.ln(10)
  pdf.write(5,f"Najtańsza sprzedaż: {min_sale} zł")
  pdf.image("./img/make_revenue.png",WIDTH/2-75,160,130,130)
  pdf.image("./img/Background.png",0,0)
  """Sixth Page"""
  pdf.add_page()
  pdf.image("./img/car.png",5, -20, WIDTH/4)
  pdf.ln(20)
  pdf.set_font('DejaVu', '', 20)
  pdf.write(5,"Analiza pracowników")
  pdf.image("./img/tabela3.png", WIDTH/2 - 45, 40, 90,150)
  pdf.image("./img/piechart_gender.png",WIDTH/2 - 50,180,100,100)
  pdf.image("./img/Background.png",0,0)

  pdf.output(filename, 'F')

if __name__ == '__main__':
  day = (datetime.today()).strftime("%d/%m/%Y")
  
  create_analytics_report(day)