# Design-Spezifikation: Omarchy-Finder (Light Mode)

## 1. Einleitung
Omarchy-Finder ist ein macOS-inspirierter Dateimanager für Omarchy (Arch-basiert) mit GTK4.  
**Standardansicht:** Galerie-Modus – große Vorschaubilder, horizontales Layout.  
**Kern-Feature:** Extrem einfaches Zuweisen von Standard-Apps pro Dateityp („Immer öffnen mit“).  
**Design-Ziel:** Klarheit, Reduktion auf das Wesentliche und nahtlose Integration in das helle Omarchy-Look-and-Feel (Light-Mode-Theme mit hellblauen Akzenten).

---

## 2. Design-Prinzipien
- **Konsistenz:** Alle Dialoge, Buttons und Icons folgen einem einheitlichen Stil.
- **Direkte Manipulation:** Drag & Drop, Inline-Umbenennung, Leertaste für Quick Look.
- **Kontextbezogen:** Nur Aktionen anzeigen, die im jeweiligen Kontext sinnvoll sind.
- **Omarchy-Integration:** Farbpalette, Fensterdekorationen und Icon-Theme automatisch aus dem hellen System-Theme übernehmen.
- **Barrierefreiheit:** Tastaturnavigation, Screenreader-Unterstützung durch korrekte GTK-Rollen.

---

## 3. Globale UI-Elemente

### 3.1 Fensteraufbau (alle Hauptansichten)
- **Headerbar (GTK HeaderBar):**
  - Links: Fenstersteuerung (Schließen, Minimieren, Maximieren) – systemtypisch.
  - Mitte: Navigationsbereich mit „Zurück“, „Vorwärts“, Pfadleiste (anklickbare Breadcrumbs), Suchfeld (Lupen-Icon).
  - Rechts: Umschalter für Ansichten (Galerie, Symbole, Liste, Spalten), ggf. Einstellungen (Zahnrad).
- **Seitenleiste (links, ein-/ausblendbar):**
  - Favoriten (frei belegbare Lesezeichen)
  - Geräte (interne/externe Laufwerke)
  - Tags (farbige Markierungen)
- **Hauptbereich:** Inhaltsansicht (Galerie, Symbole, Liste, Spalten).
- **Statusleiste (unten, optional einblendbar):**
  - Pfad des aktuellen Ordners als Text, Anzahl der Elemente, freier Speicherplatz.

### 3.2 Icons & Metaphern
- Ordner, Dateien, Laufwerke: Verwendung des systemweiten Icon-Themas (Papirus/Adwaita) im Light Mode, in der Galerie ggf. große Vorschaubilder.
- Aktionen: Standard-GTK-Symbole (edit-copy, edit-delete, document-open, etc.).

---

## 4. Bildschirme und Zustände

### 4.1 Hauptfenster – Galerie-Ansicht (Standard)
**Layout:**  
- Headerbar oben, Seitenleiste links, Hauptfläche mit horizontal scrollbaren Vorschau-Reihen (oder Grid mit Fokus auf große Kacheln).  
- Elemente: Rechteckige Karten auf hellem Hintergrund (weiß oder sehr hellgrau) mit dezentem Schatten, Vorschau (Bild, Video-Standbild, Text-Icon mit Textausschnitt) und darunter Dateiname (mittig), ggf. Tag-Farbbalken am oberen Rand.

**Interaktionen:**  
- Klick: Auswahl (einzelne Karte, Mehrfachauswahl mit Strg/Shift).  
- Doppelklick: Öffnen mit Standard-App.  
- Rechtsklick: Kontextmenü.  
- Leertaste: Quick Look für ausgewähltes Element.  
- Mausrad: Zoomen der Vorschaugröße (über Schieberegler rechts unten optional).

**Zustände:**  
- **Leer:** Illustration auf hellem Grund „Keine Dateien in diesem Ordner“ mit Hinweis auf „Dateien hier ablegen“.  
- **Ladezustand:** Platzhalter (hellgraue, skelettartige Rechtecke) während Vorschaubilder generiert werden.  
- **Fehler:** Defekte Datei – Icon mit Warndreieck, Tooltip „Vorschau nicht verfügbar“.

**Design-Notiz:** Die Galerie wirkt durch helle Karten und sanfte Schatten luftig und aufgeräumt, ähnlich einer modernen Foto-App im Hellmodus.

---

### 4.2 Hauptfenster – Symbol-Ansicht
**Layout:**  
- Raster aus Symbolen (Datei-Icon + Name darunter, mehrzeilig abgeschnitten) auf weißem oder hellgrauem Hintergrund.  
- Einstellbare Icon-Größe über Slider in der Statusleiste oder Headerbar.  
- Elemente in alphabetischer Reihenfolge (oder nach Datum, Typ umschaltbar).

**Interaktion:**  
- Inline-Umbenennung durch langsamen Doppelklick auf den Namen.  
- Drag & Drop zwischen Ordnern (auch auf Seitenleiste).

---

### 4.3 Hauptfenster – Listen-Ansicht
**Layout:**  
- Spalten: Name, Änderungsdatum, Größe, Typ.  
- Sortierung durch Klick auf Spaltenkopf.  
- Zeilen abwechselnd leicht eingefärbt (helles Blau `#F0F6FF` und Weiß).  
- Kleine Datei-Icons vor dem Namen.

---

### 4.4 Hauptfenster – Spalten-Ansicht (macOS-Klassiker)
**Layout:**  
- Mehrere vertikale Spalten nebeneinander (Miller Columns) auf hellgrauem Hintergrund.  
- Aktueller Ordner ganz links, Unterordner jeweils eine Spalte weiter rechts, Dateien in der rechten Spalte mit Vorschau.  
- Navigation: Klick auf Ordner öffnet nächste Spalte.

**Design-Notiz:** Spaltenrahmen dezent in Hellblau (`#A8C8FF`). Aktive Spalte mit hellem Blauton hinterlegt.

---

### 4.5 Seitenleiste
**Favoriten:**  
- Liste mit benutzerdefinierten Ordnern (Drag & Drop zum Hinzufügen).  
- Stern-Icon vor dem Namen.  
- Kontextmenü: „Aus Favoriten entfernen“, „Umbenennen“.
- Hintergrund: Hellgrau (`#F5F5F5`).

**Geräte:**  
- Interne Festplatte(n), USB-Sticks, Netzwerkspeicher.  
- Auswurfsymbol bei Wechseldatenträgern (rechtsbündig).  
- Füllstands-Indikator (dezent) unter dem Namen.

**Tags:**  
- Farbige Kreise mit Tag-Namen.  
- Klick filtert die Hauptansicht nach diesem Tag.  
- Kontextmenü: „Neuen Tag erstellen“, „Tag bearbeiten“.

---

### 4.6 Kontextmenü (Rechtsklick)
**Struktur (für Datei):**  
- Öffnen  
- Öffnen mit ▶ (Untermenü mit vorgeschlagenen Apps)  
  - Immer mit dieser App öffnen (Stern-Icon, persistent)  
  - Andere Anwendung auswählen …  
- ─────────────  
- In den Papierkorb verschieben  
- Umbenennen  
- Informationen (Eigenschaften)  
- Tags ▶ (Untermenü mit Farbauswahl)  
- ─────────────  
- Kopieren  
- Ausschneiden  
- ─────────────  
- Quick Look (wenn nicht per Leertaste)

**Struktur (für Ordner):**  
- Öffnen  
- Im Terminal öffnen (optional)  
- ─────────────  
- In den Papierkorb verschieben  
- Umbenennen  
- Informationen

**Struktur (Hintergrund):**  
- Neuer Ordner  
- Neue Datei ▶ (leer, Textdokument, etc.)  
- ─────────────  
- Eigenschaften des Ordners  
- Einsetzen (wenn Zwischenablage gefüllt)

**Darstellung:** Hellblau akzentuierte Auswahl (Hover-Hintergrund `#E5F0FF`).

---

### 4.7 Dialog „Informationen“ (Eigenschaften)
**Layout:**  
- Fenster mit Registerkarten: Allgemein, Berechtigungen, Tags, Vorschau.  
- **Allgemein:** Icon, Dateiname, Pfad, Größe, Änderungsdatum, MIME-Typ.  
- **Berechtigungen:** Matrix aus Lesen/Schreiben/Ausführen für Besitzer/Gruppe/Andere (umschaltbare Checkboxen).  
- **Tags:** Liste der zugewiesenen Tags mit X-Button zum Entfernen; „Tag hinzufügen“-Dropdown.  
- **Vorschau:** Großes Vorschaubild oder erster Textabschnitt.
- Hintergrund des Dialogs: Weiß, Registerkartenleiste in Hellblau (`#D9E9FF`).

**Buttons:** „Schließen“ (und ggf. „Übernehmen“ bei Berechtigungen).

---

### 4.8 Quick Look (Vorschau-Overlay)
**Auslöser:** Leertaste bei ausgewählter Datei.  
**Darstellung:**  
- Großes Overlay mit halbtransparentem weißem Hintergrund (RGBA `255,255,255,0.85`), zentriert.  
- Inhalt: Vollbild-Vorschau (Bild, Text mit Scrollbar, Video mit Abspiel-Controls, unbekanntes Format mit Icon).  
- Header: Dateiname, Schließen-Button (X), Button „Mit Standard-App öffnen“ – alle in dunkler Schrift auf hellem Grund.  
- Navigation: Pfeiltasten links/rechts blättern durch Ordnerinhalt.  
- Scrollen/Swipen für Text-/PDF-Dokumente.

---

### 4.9 Einstellungsfenster – Standard-Apps verwalten
**Aufbau:**  
- Seitenleiste links mit Dateityp-Kategorien (Bilder, Dokumente, Videos, Audio, Archive, Sonstige) – Hintergrund Hellblau-Grau.  
- Rechter Bereich: Liste der MIME-Types der gewählten Kategorie, je Zeile ein Dateityp (z.B. „JPEG-Bild .jpg“).  
- Pro Zeile: Aktuell zugewiesene App als Text + Icon; Button „Ändern“.  
- Klick auf „Ändern“ öffnet Auswahl-Dialog (siehe 4.10).  
- Zusätzlich Button „Systemvorgabe wiederherstellen“ für den selektierten Typ.

**Allgemeine Optionen (unten):**  
- „Immer vor dem Öffnen fragen“ als globale Checkbox (deaktiviert Standard-App-Zuweisungen).

---

### 4.10 Auswahl-Dialog „Anwendung auswählen“
**Layout:**  
- Liste empfohlener Apps (die den MIME-Typ unterstützen, aus dem System).  
- Jede App mit Icon und Namen, Hintergrund Weiß, Hover hellblau.  
- Suchleiste oben, um schnell zu filtern.  
- Button „Andere …“ um eine beliebige .desktop-Datei oder ausführbare Datei zu suchen.  
- Checkbox „Für alle Dateien dieses Typs verwenden“ (falls der Dialog aus „Öffnen mit“ kommt).  
- Buttons: „Öffnen“ (hellblau) und „Abbrechen“ (neutral).

---

### 4.11 Inline-Umbenennung (auch im Kontextmenü erreichbar)
**Verhalten:**  
- Name wird im aktuellen View zum editierbaren Textfeld (die Datei bleibt an ihrer Position).  
- Textfeld mit hellblauem Fokusrahmen (`#A0C4FF`).  
- Bestätigung mit Enter oder Klick außerhalb, Abbruch mit Escape.  
- Validierung: Keine ungültigen Zeichen, Warnung bei Namenskonflikt (Overlay: „Name bereits vorhanden. Überschreiben?“).

---

### 4.12 Fortschrittsdialog (Kopieren/Verschieben/Löschen)
**Layout:**  
- Modales Fenster mit Dateiliste (Icon + Name) und Gesamtfortschrittsbalken (hellblau gefüllt).  
- Button „Abbrechen“ (bricht gesamte Operation ab).  
- Bei Konflikten: Automatisch pausieren und Konfliktdialog einblenden (siehe 4.13).  
- Minimierbar in eine Benachrichtigung in der Statusleiste (mit Fortschritt-Badge).  
- Hintergrund: Weiß.

---

### 4.13 Dateikonflikt-Dialog
**Auslöser:** Beim Kopieren/Verschieben existiert bereits eine Datei mit gleichem Namen.  
**Inhalt:**  
- Meldung: „Die Datei ‚Beispiel.txt‘ existiert bereits am Zielort.“  
- Anzeige beider Dateien mit Pfad, Größe, Datum.  
- Optionen:  
  - „Überschreiben“  
  - „Beide behalten“ (umbenennen zu „Beispiel(1).txt“)  
  - „Überspringen“  
- Checkbox „Für alle Konflikte so verfahren“ (für Batch-Operationen).  
- Hervorhebung der Option „Beide behalten“ als empfohlene Aktion (hellblau unterlegt).

---

### 4.14 Löschbestätigung
**Layout:**  
- Standard-GTK-Dialog mit Frage „Möchten Sie die Datei ‚XYZ‘ wirklich in den Papierkorb verschieben?“  
- Option: „Datei endgültig löschen (unwiderruflich)“ (mit Warnsymbol).  
- Buttons: „Abbrechen“, „Löschen“ (Löschen in hellrotem Ton zur Warnung).  
- Hintergrund weiß.

---

### 4.15 Leerer Ordner (Empty State)
**Galerie-Ansicht:**  
- Zentrierte, dezente Grafik (z.B. ein Ordnersymbol mit einem Pfeil, der nach unten zeigt) in Hellblau-Grau.  
- Text: „Dieser Ordner ist leer. Ziehen Sie Dateien hierher.“  
- Button „Neue Datei erstellen“ (optional).

**Andere Ansichten:**  
- Einfache Textzeile „Keine Elemente“ auf weißem Grund.

---

### 4.16 Fehlerzustände
- **Keine Zugriffsrechte:** Icon mit Schloss, Text „Zugriff verweigert“, Button „Berechtigungen ändern“ (öffnet Info-Dialog mit Reiter Berechtigungen).
- **Nicht lesbares Medium:** Icon mit Warndreieck, Text „Medium nicht lesbar“.
- **Netzwerkfehler (bei Remote-Freigaben):** Wiederholen-Button, Fortschrittsanzeige für erneuten Verbindungsversuch.
- Hintergrundfarbe: Leicht rötlicher Hinweis (z.B. `#FFF0F0`), um den Fehlerstatus zu unterstreichen.

---

### 4.17 Willkommens-Bildschirm (erster Start oder bei Update)
**Layout:**  
- Begrüßungsdialog mit Omarchy-Finder Logo (in Omarchy-Hellblau).  
- Kurze Einführung: „Ihr persönlicher Dateimanager mit smarter Vorschau und einfacher App-Verknüpfung.“  
- Checkbox „Galerie-Ansicht als Standard verwenden“ (vorab angehakt).  
- Button „Los geht’s“ (hellblau).  
- Hintergrund weiß mit dezentem Verlauf.

---

### 4.18 Über-Dialog
- Programmname, Version, Entwickler.  
- Link zur Omarchy-Webseite, Lizenzinformationen.  
- Danksagungen an die Community.  
- Heller, klarer Dialoghintergrund.

---

## 5. Zustands- und Interaktions-Matrix (Designer-Referenz)

| Element | Zustand | Visuelles Feedback |
|--------|--------|-------------------|
| Galerie-Kachel | Normal | Weiß mit hellem Schatten, Rand `#E0E0E0` |
| | Hover | Kachel leicht vergrößert (Zoom-Effekt), Hintergrund `#F5FAFF`, Rand hellblau |
| | Ausgewählt | Heller blauer Rahmen (`#2E9AFE`) + Häkchen-Icon Ecke |
| | Drag-Quelle | Transparent (50% Deckkraft) |
| | Drop-Ziel (Ordner) | Ordner-Icon pulsiert oder leuchtet hellblau |
| Schaltflächen (allg.) | Hover | Hintergrund `#E5F0FF` |
| | Gedrückt | Leichter 3D-Effekt (GTK-Standard), Rand etwas dunkler blau |
| Seitenleiste (Favorit) | Drag over | Einfüge-Indikator (horizontale hellblaue Linie) |
| Quick Look | Öffnen/Schließen | Sanfte Ein-/Ausblend-Animation (250ms Fade) über hellem Overlay |
| Fortschrittsdialog | Minimiert | In Statusleiste: Icon mit Fortschrittsring und Prozentzahl, Ring hellblau |

---

## 6. Farben & Typografie (an Light-Mode-Omarchy-Theme gebunden)
- **Primärfarbe:** Hellblau `#2E9AFE` (für Akzente, Auswahlrahmen, Buttons).  
- **Hintergrund Hauptfläche:** Weiß `#FFFFFF` oder sehr helles Grau `#FAFAFA`.  
- **Seitenleiste / Headerbar Hintergrund:** Hellgrau `#F5F5F5`.  
- **Schrift:** System-Standardschrift (z.B. Cantarell 10pt) in dunklem Grau `#333333`. Dateinamen in Galerie etwas kleiner (9pt).  
- **Icons:** 16px für Seitenleiste/Toolbar, 24/32/48/64/128px für Symbol-Ansicht, bis zu 256px für Galerie-Vorschaubilder.
- **Fehlerhintergrund:** Zartrosa `#FFF0F0`, Erfolg/Hinweis: Zartgrün `#F0FFF0` (optional).

---

## 7. Übergabe an den Designer
Bitte erstelle auf Basis dieser Spezifikation:
1. **Wireframes** für alle genannten Bildschirme (1–18), inklusive Hover-, Auswahl- und Fehlerzuständen – durchgängig im Light Mode.
2. **Interaktiver Prototyp** für die Galerie-Ansicht (Navigation, Zoom, Quick Look) und das „Immer öffnen mit“-Menü mit hellem Farbschema.
3. **Style-Guide** mit genauen Farbwerten (Hellblau-Akzente, Hintergründe, Textfarben), Abständen, Icon-Größen und Schriftstilen.
4. **Mockup-Reihe** als High-Fidelity-Screenshots für das Omarchy-Repository und Beta-Ankündigungen im hellen Erscheinungsbild.

Alle Screens sollten im 16:10-Format (z.B. 1440×900) als Ausgangsgröße angelegt werden, mit flexiblen Layouts für unterschiedliche Fenstergrößen.
