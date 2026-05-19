# Uppgift 4.
# Version 1,skriv ett program som kan omvandla en temperatur i grader Celsius till grader Fahrenheit.
# Formel för konvertering mellan temperaturenheter:
# C = (F - 32) / 1.8
# F = 1.8 * C + 32
# Version 2: fråga först användaren om man vill ange temperaturen i Celsius eller Fahrenheit. Sedan räknar programmet om till den andra temperaturen.
# Version 3: Om temperaturen är under 10°C ska programmet föreslå att man ta på sig vinterkläder. Om temperaturen är minst 20°C ska programmet föreslå att man packar badkläder.

grader_celsius = input("Skriv in en temperatur i grader Celsius: ")
grader_celsius = float(grader_celsius)
grader_fahrenheit = 1.8 * grader_celsius + 32
print("Det blir " + str(grader_fahrenheit) + " grader Fahrenheit.")
