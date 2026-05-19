# Tottenham spelar mot Liverpool i Champions League.
# Skriv ett program som frågar användaren hur många mål respektive lag gjorde, och talar om vilket lag som vann.
# Exempel på output:
# Matchen är över, nu ska vi räkna ut resultatet!
# Hur många mål gjorde Tottenham? 2
# Hur många mål gjorde Liverpool? 1
# Tottenham vann!
#
# Version 2: programmet ska tala om ifall det blev oavgjort.
# Version 3: nu ska programmet tala om hur många mål mer laget vann med. Exempel: Tottenham vann med 1 mål!
#
# Eftersom det finns tre möjliga utfall (lag 1 vinst, lag 2 vinst, oavgjort) behöver du minst tre testfall.
# Hitta på värden som du kan använda för att testa alla möjliga utfall.

print("Tottenham har spelat mot Liverpool i Champions League. \nMatchen är över, nu ska vi räkna ut resultatet!")
score_tottenham = input("Hur många mål gjorde Tottenham? ")
score_tottenham = int(score_tottenham)
score_liverpool = input("Hur många mål gjorde Liverpool? ")
score_liverpool = int(score_liverpool)

if score_tottenham > score_liverpool:
    print("Tottenham vann med " + str(score_tottenham - score_liverpool) + " mål!")
elif score_liverpool > score_tottenham:
    print("Liverpool vann med " + str(score_liverpool - score_tottenham) + " mål!")
else:
    print("Det blev oavgjort.")