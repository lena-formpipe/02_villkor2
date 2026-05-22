# uppgift 1

# Vad är syftet med koden?
#       Att räkna ut hur mycket rabatt en köpare får baserat på originalpriset, och berätta det för köparen.
# Testkör koden med några olika värden.
#     Om värdet == 100 så kraschar det, tar bara hänsyn < 100
#     Om värdet >= 300 så summeras BÅDA rabatterna och fel slutpris beräknas
#       Korrigerat: if price >= level1 and price < level2:
#     Måste omvandla final_price till sträng för utskrift, eller gör f"
#       Korrigerat: str(final_price)
#     Om priset <100 blir det ingen rabatt, men det skrivs ut som att det vore en rabatt
#       Korrigerat: else:
#           print("Du har inte uppnått någon rabatt, priset är " + str(final_price))
# Finns det några direkta fel i koden? (fel som gör att programmet kraschar)
#           Ja, se beskrivning och rättning i koden
# Finns det logiska fel? (programmet gör något annat än det är tänkt)
#           Ja, se beskrivning och rättning i koden
# Diskutera möjliga lösningar på felen ni hittat.
# Diskutera möjliga förbättringar på koden.
#      Kunden vet inte om vilka nivåer som gäller, eller att det finns en rabattstege. Skriv ut detta.

is_member = False
level1 = 100
level2 = 300
discount = 0

print("Vid köp >=300 kr ges 25% rabatt.")
print("Vid köp >=100 kr ges 10% rabatt.")
price = input("Välkommen, köp något dyrt: ")
price = float(price)
if price >= level1 and price < level2:
    print("Grattis! Du har avancerat till nivå 1 och får 10% rabatt.")
    discount = discount + 10 # borde vara *?
if price >= level2:
    print("Grattis! Du har avancerat till nivå 2 och får 25% rabatt.")
    discount = discount +25  # borde vara *

final_price = price * (100 - discount)/ 100

if discount > 0:
    print("Efter rabatten blir priset.... " + str(final_price)) # ska vara sträng?
else:
    print("Du har inte uppnått någon rabatt, priset är " + str(final_price))


