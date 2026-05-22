# uppgift 5 miniräknare
# 1 - Gör ett program som frågar användaren efter 3 tal.
# Sedan ska det räkna ut vad summan blir, och skriva ut på konsolen. (summa: tal1 + tal2 + tal3)

# 2 - Programmet ska tala om vilket som är det största talet, utan att använda Python-funktionen max.
# Använd i stället if/elif/else. Fundera på om man kan lösa uppgiften på olika sätt.

# 3 Programmet ska tala om ifall två av talen är lika, eller alla tre är lika.

# 4 Programmet ska tala om vilket som är det mellersta talet.
# Observera att det bara finns ett mellersta tal om alla tre är olika, eller alla tre är lika.
# (Om talen skulle vara till exempel 2, 2, 5 så räknas inget av dem som mellerst i den här uppgiften.)

print("Det här är uppgift 5 miniräknare i kursen Testautomation med Python. \nDu ska ange tre heltal.")
tal_1 = int(input("Ange första heltalet: "))
tal_2 = int(input("Ange andra heltalet: "))
tal_3 = int(input("Ange tredje heltalet: "))
# parameter för att kunna avgöra om alla tal är olika, initialt sätta till False
alla_tal_olika = False

# summera talen och skriv ut
summa = tal_1 + tal_2 + tal_3
print(f"Summan av de tre talen blir: {summa}")

# kontrollera vilket tal som är störst
if tal_1 > tal_2 and tal_1 > tal_3:
    print(f"Det största talet är {tal_1}")
elif tal_2 > tal_1 and tal_2 > tal_3:
    print(f"Det största talet är {tal_2}")
elif tal_3 > tal_1 and tal_3 > tal_2:
    print(f"Det största talet är {tal_3}")
else:
    print("Det finns inget enskilt tal som är störst.")

# kontrollera om något av talet är lika
if tal_1==tal_2 and tal_2==tal_3:
    print(f"Alla tre talen är lika. Värde {tal_1}")
elif tal_1==tal_2:
    print(f"Första och andra talet är lika. Värde {tal_1}")
elif tal_1==tal_3:
    print(f"Första och tredje talet är lika. Värde {tal_1}")
elif tal_2==tal_3:
    print(f"Andra och tredje talet är lika. Värde {tal_2}")
# om alla tal är olika sätter vi parameter alla_tal_olika = true
else:
    print("Alla tal är olika.")
    alla_tal_olika = True

# om alla tal är olika ska vi hitta det mellersta talet
# vi går bara in i if-satsen om så är fallet
if alla_tal_olika == True:
    # tal_1 är mellersta talet
    if (tal_1 > tal_2 and tal_1 < tal_3) or (tal_1 < tal_2 and tal_1 > tal_3):
        print(f"Det mellersta värdet är första talet du angav, med värde {tal_1}")
    # tal_2 är mellersta talet
    elif (tal_2 > tal_1 and tal_2 < tal_3) or (tal_2 < tal_1 and tal_2 > tal_3):
        print(f"Det mellersta värdet är andra talet du angav, med värde {tal_2}")
    elif (tal_3 > tal_1 and tal_3 < tal_2) or (tal_3 < tal_1 and tal_3 > tal_2):
        print(f"Det mellersta värdet är tredje talet du angav, med värde {tal_3}")