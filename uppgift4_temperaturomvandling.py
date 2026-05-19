# Uppgift 4.
# Version 1,skriv ett program som kan omvandla en temperatur i grader Celsius till grader Fahrenheit.
# Formel för konvertering mellan temperaturenheter:
# C = (F - 32) / 1.8
# F = 1.8 * C + 32
# Version 2: fråga först användaren om man vill ange temperaturen i Celsius eller Fahrenheit. Sedan räknar programmet om till den andra temperaturen.
# Version 3: Om temperaturen är under 10°C ska programmet föreslå att man ta på sig vinterkläder. Om temperaturen är minst 20°C ska programmet föreslå att man packar badkläder.

# Kommenterar bort version 1:
# grader_celsius = input("Skriv in en temperatur i grader Celsius: ")
# grader_celsius = float(grader_celsius)
# grader_fahrenheit = 1.8 * grader_celsius + 32
# print("Det blir " + str(grader_fahrenheit) + " grader Fahrenheit.")

print("Detta program kan omvandla grader Celcius till Fahrenheit, eller vice versa.")
typ_temperatur = input("Vill du ange celcius eller fahrenheit? \nAnge C eller F: ")

antal_grader = input("Ange antal grader: ")
antal_grader = float(antal_grader)

# om konvertering från celsius till fahrenheit
if (typ_temperatur == "C" or typ_temperatur == "c"):
    grader_fahrenheit = 1.8 * antal_grader + 32
    print( str(antal_grader) + " grader celsius blir " + str(round(grader_fahrenheit, 2)) + " grader Fahrenheit.")
    # om det är under 10 celsius/50 fahrenheit
    if grader_fahrenheit < 50:
        print("Kallt! Ta på dig vinterkläder!")
    # om det är över 20 celsius/50 fahrenheit
    if grader_fahrenheit > 68:
        print("Varmt! Packa badkläder!")

# eller om konvertering från fahrenheit till celsius
elif (typ_temperatur == "F" or typ_temperatur == "f"):
    grader_celsius = (antal_grader - 32)/1.8
    print(str(antal_grader) + " grader fahrenheit blir " + str(round(grader_celsius,2)) + " grader Celsius.")
    # om det är under 10 celsius/50 fahrenheit
    if grader_celsius < 10:
        print("Kallt! Ta på dig vinterkläder!")
    # om det är över 20 celsius/50 fahrenheit
    if grader_celsius > 20:
        print("Varmt! Packa badkläder!")

# eller felmeddelande om användaren inte angett C eller F
else:
    print("Du måste ange C eller F för att programmet ska fungera")