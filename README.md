# Programmering Python – Avancerat projekt

## Projektidé och syfte
Detta projekt är ett enkelt kontaktregister utvecklat i Python som körs i terminalen.
Syftet med projektet är att träna på att planera, strukturera och implementera ett större
program med hjälp av funktioner, datastrukturer, loopar och villkorssatser.

Projektet är en del av kursen Programmering och genomförs som ett avancerat projekt
(Aktivitet 10 – Design & planering och Aktivitet 11 – Implementation).

## Funktioner
Programmet erbjuder följande funktioner:
- Lägga till nya kontakter genom att ange namn och telefonnummer
- Visa alla sparade kontakter i en numrerad lista
- Navigera i programmet via en meny
- Avsluta programmet på ett kontrollerat sätt

## Programstruktur
Programmet är uppdelat i flera funktioner för att göra koden tydlig och lätt att underhålla:
- `show_menu()` visar huvudmenyn
- `add_contact()` hanterar inmatning och sparande av nya kontakter
- `show_contacts()` visar alla sparade kontakter
- `main()` styr programmets flöde med hjälp av en loop och användarens val

## Testning och förbättring
Programmet har testats med både korrekt och felaktig inmatning.
Validering har lagts till för att:
- Förhindra tomma namn
- Säkerställa att namn endast innehåller bokstäver
- Säkerställa att telefonnummer endast innehåller siffror och exakt 10 tecken

Detta förbättrar programmets stabilitet och användarvänlighet.
Exempel på tester inkluderar inmatning av siffror i namn, bokstäver i telefonnummer samt tomma fält.
Testningen gjorde det möjligt att tidigt upptäcka fel och förbättra programmets logik.

## Datastrukturer
- Kontakter lagras i en lista
- Varje kontakt representeras av ett dictionary med nycklarna:
- `name`
- `phone`

Denna struktur gör det enkelt att lägga till, visa och hantera kontakter.

## Hur man kör programmet
Programmet körs i terminalen med följande kommando:

```bash
python main.py