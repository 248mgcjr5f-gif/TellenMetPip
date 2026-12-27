# Tellen met Pip – iOS-app (iPhone + iPad)

Dit is het spel "Tellen met Pip" als echte iOS-app, volledig offline. Het spel zit in
`TellenMetPip/Web/index.html` en is hetzelfde als de webversie in Claude.

## Wat je nodig hebt
- Een Mac met **Xcode** (gratis in de Mac App Store)
- Een Apple ID (gratis) om op je eigen iPhone/iPad te testen
- Een **Apple Developer-account** (€99/jaar) als je de app in de App Store of via TestFlight wil zetten

## Op je eigen iPhone of iPad zetten
1. Open `TellenMetPip.xcodeproj` in Xcode.
2. Klik links op het blauwe projecticoon → target **TellenMetPip** → tab **Signing & Capabilities**.
3. Kies bij **Team** je Apple ID (eventueel eerst toevoegen via Xcode → Settings → Accounts).
4. Pas de **Bundle Identifier** aan naar iets unieks, bv. `be.jouwnaam.tellenmetpip`.
5. Sluit je iPhone/iPad aan met een kabel, kies het toestel bovenaan in Xcode en druk op ▶︎ (Run).
6. De eerste keer: op het toestel naar **Instellingen → Algemeen → VPN en apparaatbeheer** en je
   ontwikkelaarsprofiel vertrouwen. Op iOS 16+ moet ook **Ontwikkelaarsmodus** aan staan
   (Instellingen → Privacy en beveiliging).

> Met een gratis Apple ID werkt de app 7 dagen; daarna opnieuw op ▶︎ drukken. Met een betaald
> developer-account is dat 1 jaar, of onbeperkt via TestFlight/App Store.

Testen zonder toestel kan ook: kies een iPhone- of iPad-simulator en druk op ▶︎.

## Wat de app doet bovenop de webversie
- Werkt volledig offline (stem, muziek, lettertype en tekeningen zitten in de app).
- Geluid speelt ook als de stille-modus-schakelaar aan staat.
- Geen inzoomen, geen tekstselectie of menu's bij lang drukken: voelt als een gewone app.
- iPhone: staand. iPad: alle richtingen (ook naast een andere app).
- Kindveilig: de app gaat nooit naar het internet en verzamelt geen gegevens.
- Spelers, sterren, agenda en huisje blijven bewaard op het toestel.

## Het spel later bijwerken
Pas `TellenMetPip/Web/index.html` aan en druk opnieuw op ▶︎ in Xcode.
Pas je het spel aan in Claude? Download de nieuwe versie als HTML en vervang dat bestand (zelfde naam houden).
Verhoog voor de App Store ook **Version** of **Build** onder target → General.

## Naar de App Store
1. In Xcode: kies **Any iOS Device** → menu **Product → Archive** → **Distribute App**.
2. In App Store Connect maak je de app aan (naam, beschrijving, schermafbeeldingen van iPhone én iPad).
3. Tips specifiek voor dit spel:
   - **Categorie:** Onderwijs (of Spellen → Educatief). Je kan kiezen voor de **Kids-categorie**
     (leeftijd 5 en jonger / 6–8). Het spel heeft al een "alleen voor volwassenen"-poort voor de
     instellingen, wat Apple voor kinder-apps vraagt.
   - **Privacy ("App Privacy"):** kies "Geen gegevens verzameld". Er zit een privacymanifest in de app.
   - **Leeftijdsclassificatie:** 4+.
   - Schermafbeeldingen maak je het makkelijkst in de simulator (⌘S).
