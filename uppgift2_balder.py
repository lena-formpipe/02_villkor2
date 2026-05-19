# Uppgift 2
# För att få åka Balder på Liseberg måste man vara 130 cm lång.
# Skriv ett program som kan säga om man får åka!
# 1.	Fråga användaren hur lång man är (i cm)
# 2.	Skriv ut antingen "Du får åka!" eller "Du får inte åka"

# Skriv in följande värden för att testa att ditt program gjort rätt:
# A.	121 cm (får inte åka)
# B.	130 cm (får åka)
# C.	155 cm (får åka)
#
# Diskutera:
# ●	Varför just tre värden?
# ●	Varför dessa värden?
# ●	Skulle det vara bra att lägga till testvärdet 129 cm?

length_limit = 130
print("För att få åka Balder på Liseberg måste man vara 130 cm lång.")
your_length = input("Hur lång är du, ange i centimeter: ")
your_length = float(your_length)

# ett negativt värde på length_difference innebär att man får åka
# ett positivt värde på lenght_difference innebär att man måste växa samma antal cm för att få åka.
length_difference = length_limit - your_length

if length_difference <= 0:
    print("Grattis! Du får åka Balder!")

# vid endast två alternativ används oftast enbart else:
else:
    print("Tyvärr, du får inte åka Balder.")
    print("Du måste växa " +str(length_difference) + " cm till innan du får åka Balder.")

