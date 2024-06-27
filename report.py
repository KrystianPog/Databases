from fpdf import FPDF
from datetime import datetime, timedelta
import os

WIDTH = 210
HEIGHT = 297

def create_title(day, pdf):
  pdf.set_font('Arial', '', 24)  
  pdf.ln(60)
  pdf.image("car.png",5, -10, WIDTH/2.5)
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
  ''' Second Page '''
  pdf.add_page()
  pdf.image("car.png",5, -20, WIDTH/4)
  pdf.output(filename, 'F')

if __name__ == '__main__':
  day = (datetime.today()).strftime("%d/%m/%Y")
  
  create_analytics_report(day)