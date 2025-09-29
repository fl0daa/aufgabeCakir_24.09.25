print("||============== Ihre Bestellung ================||")    # Rahmen
print("||ganz schön kniffelig ihre kack Bestellung...||")       # Überschrift
print("||Produkt   :           Tastatur||")                     # Posten
print("||NettoPreis:            79.99 €||")                     # Nettppreis
NettoPreis=79.99                                                # ich definiere: das wort "NettoPreis" entspricht der Zahl 79.99
a=NettoPreis*1.19                                               # mit einer formel den Bruttopreis errechnen
print("||inkl. +19% MwSt.:     ", round(a, 2) ,"€||")           # Ausgabe Bruttopreis (gerundet mit "round(Zahl, Nachkommastellen)"
x=int(input("||Stückzahl eingeben:          "))                 # Benutzereingabe Stückzahl (nur ganze Zahlen)
print("||Stückzahl :                ", x,"||")                  # Ausgabe Stückzahl
y=a*x                                                           # Berechnungsformel Bruttopreis*Stückzahl
print("||Summe     :          ", round(y, 2) ,"€||")            # Ausgabe der Summe gerundet auf 2 Stellen nach dem Komma
print("||================================================||")   # Rahmen 
