#Zinsberechnung
print("==========================")
x=float(input("Betrag Eingeben: "))      #Geldbetrag von dem der Zinssatz errechnent wird
print("Betrag:", x)
z=float(input("Zinssatz als Kommazahl eingeben: "))    #Zinssatz 2%
print("Zinsen:", z)
y=x+z
print("Gesamt:", y, "pro Monat")
a=x*12
b=z*12
c=y*12
print("Betrag/ Jahr: ", round(a, 2))
print("Zinsen/ Jahr: ", round(b ,2))
print("Gesamt/ Jahr: ", round(c, 2))
print("==========================")