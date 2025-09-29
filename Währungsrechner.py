#Währungsrechner
Wechselkurs=1.08
c=Wechselkurs
print("========Cakir Aufgabe3 Währungsrechner=========")
print("||EUR ZU DOLLAR:")
print("||1 Euro =", c, "Dollar")
x=float(input("||Wie viele Euro möchtest du in Dollar umrechnen?"))
y=x*c
print(x, "||Eur sind ", round(y, 2), "Dollar" )
print("===============================================")
print("||Dollars zu Euros")
print("||1 Dollar=",round(1/c, 2) , " Euro")
a=float(input("||wieviele Dollar möchtest du in Euro umrechnen?"))
b=a*(1/c)
print("||", a, "Euro sind", round(b, 2), "Dollar")
print("================================================")