### 🗺️ Projekt-Roadmap: "Omarchy-Finder" (angepasst)

**Zentrale Leitplanken:**
- **Sprache:** Python 3 mit PyGObject (GTK4) – der einfachste und schnellste Weg zur nativen GTK4-Anwendung.
- **Standardansicht:** Die Galerie-Ansicht ist die voreingestellte Ansicht nach dem Start.
- **Kernfeature:** Ein unkompliziertes, fast spielerisches System, um Dateitypen dauerhaft mit Standard-Apps zu verknüpfen (z. B. „Immer öffnen mit“).

| Phase | Zeitplan (ca.) | Kernziele & Aufgabenpakete | Meilenstein (Deliverable) |
| :--- | :--- | :--- | :--- |
| **Phase 1: Fundament & Galerie-Modus** | Woche 1–2 | **Entwicklungsumgebung einrichten**<br>- Omarchy-System (VM oder Hardware) aufsetzen.<br>- Python 3, `pip`, PyGObject und die GTK4-Bibliotheken installieren.<br>- Build- und Startskript für das Projekt anlegen.<br>**Grundlegendes Fenster & Galerie**<br>- Ein GTK4-`ApplicationWindow` mit Headerbar, Zurück/Vorwärts-Knöpfen und Adressleiste erstellen.<br>- Die **Galerie-Ansicht** (`GtkListView` mit horizontalem, zoombarem Layout) als Standard-Startansicht implementieren.<br>- Vorschaubilder für Bilder, Textdokumente und Videos mittels GIO und ggf. `GdkPixbuf` laden und anzeigen. | Eine startbare App, die im Galerie-Modus die Inhalte eines Ordners mit Vorschaubildern zeigt. |
| **Phase 2: Kernfunktionen & Dateisystem** | Woche 3–5 | **Dateisystem-Zugriff**<br>- Alle Standard-Operationen über GIO abbilden: Öffnen, Kopieren, Verschieben, Löschen, Umbenennen.<br>- Fortschrittsanzeige für längere Aktionen (`GtkProgressBar`).<br>**Alternative Ansichten**<br>- Icons-Ansicht (`GtkGridView`) und Listen-Ansicht (`GtkColumnView`) ergänzen.<br>- Umschalter in der Toolbar, um zwischen Galerie, Icons und Liste zu wechseln.<br>**Kontextmenü & Tastenkürzel**<br>- Rechtsklick-Menü (`GtkPopover`) mit grundlegenden Aktionen („Öffnen“, „Öffnen mit…“).<br>- Wichtige Shortcuts hinterlegen (Entf, Strg+C/V, Return zum Öffnen). | Ein funktionaler Dateimanager mit Galerie-, Icons- und Listenmodus, der alle Basis-Dateiaktionen beherrscht. |
| **Phase 3: „Öffnen mit“ – das Herzstück** | Woche 6–8 | **Intelligentes „Öffnen mit“-Menü**<br>- Beim Rechtsklick auf eine Datei wird eine Liste passender Anwendungen aus dem System (anhand des MIME-Typs) angezeigt.<br>- Eine Option **„Immer mit dieser App öffnen“** einbauen, die die MIME-Zuordnung persistent speichert.<br>**Einfacher Standard-App-Manager**<br>- Ein eigenes Einstellungsfenster (`GtkWindow`), in dem für häufige Dateitypen (z. B. `.txt`, `.jpg`) die Standard-App per Dropdown oder Drag-and-Drop von `.desktop`-Dateien festgelegt werden kann.<br>- Zusätzlich: Eine Schaltfläche **„Standard-App zurücksetzen“**, die auf die Systemvorgabe zurückspringt. | Das „Immer öffnen mit“-Feature funktioniert zuverlässig; der Benutzer kann beliebige Dateitypen dauerhaft mit seiner Lieblings-App verknüpfen. |
| **Phase 4: Feinschliff & Omarchy-Integration** | Woche 9–12 | **Look & Feel wie Omarchy**<br>- Das Farbschema von Omarchy (Hyprland-Theme) automatisch erkennen und für die App übernehmen.<br>- Icons und Schriftarten an das Omarchy-Erscheinungsbild anpassen.<br>**Quick Look und Suchfunktion**<br>- Eine Vorschau-Leiste (Quick Look) für markierte Dateien, die beim Tippen der Leertaste erscheint.<br>- Echtzeit-Suche im aktuellen Ordner mit Texteingabe in der Adressleiste.<br>**Leistungsoptimierung**<br>- Asynchrone Vorschau-Erzeugung, damit die Galerie-Ansicht auch bei vielen Bildern flüssig bleibt.<br>- Tests mit großen Verzeichnissen (>10.000 Einträge). | Die App fügt sich optisch nahtlos in Omarchy ein und bleibt bei intensiver Nutzung performant. |
| **Phase 5: Beta & Release** | Woche 13–16 | **Beta-Testprogramm**<br>- Aufruf in der Omarchy-Community, um Feedback zur Bedienung und besonders zum Standard-App-Manager zu sammeln.<br>**Paketierung**<br>- Bereitstellung als Flatpak (mit allen GTK4-Abhängigkeiten) und/oder als AUR-Paket (`omarchy-finder`).<br>- Einfaches Installationsskript, das die App in das Omarchy-Startmenü integriert.<br>**Dokumentation**<br>- Ein kurzes Benutzerhandbuch, das vor allem die einfache Zuweisung von Standard-Apps erklärt. | Stabile Version 1.0 verfügbar, installierbar über Flatpak und AUR, mit Fokus auf dem einfachen Standard-App-Management. |

---

### 🛠️ Aktualisierte technische Entscheidungen

- **Sprache & Framework:** **Python 3 + PyGObject.**  
  *Vorteil:* Kein Kompilieren, schnelle Prototypen, riesige Standardbibliothek, und direkter Zugriff auf alle GTK4-Widgets. Der Code bleibt kurz und gut wartbar – ideal für einen Dateimanager, bei dem viele OS-Aufrufe anfallen.
- **GTK4-Widgets:**  
  Für die Galerie-Ansicht eignet sich ein `GtkListView` mit einer horizontalen `GtkBox` und Thumbnails. Für Icons `GtkGridView`, für Listen `GtkColumnView`.
- **MIME-Datenbank:** Nutzung des systemeigenen `xdg-mime` und der `python-magic`-Bibliothek, um Dateitypen zu erkennen und passende Apps (aus `/usr/share/applications`) aufzulisten.

---

### 🔍 Empfohlene Ressourcen für den Einstieg (Python/GTK4)

- **PyGObject-Dokumentation:** [Python GTK 4 Tutorial](https://python-gtk-3-tutorial.readthedocs.io/en/latest/) (basiert oft noch auf GTK3, aber Konzepte übertragbar; die offizielle GTK4-API für Python ist unter [lazka.github.io/pgi-docs](https://lazka.github.io/pgi-docs/) verfügbar)
- **GTK4-Demos:** Das Repository [GTK4-Python-Demos](https://github.com/Taiko2k/GTK4PythonDemos) hilft beim schnellen Einstieg.
- **MIME-Infos:** Das Kommandozeilentool `gio mime` und die Bibliothek `mimetypes` in Python.

---

### 📋 Nächste Schritte

Die Roadmap ist nun vollständig auf Ihre Wünsche zugeschnitten. Wenn Sie einverstanden sind, können wir mit der Detailplanung für **Phase 1** beginnen – zum Beispiel die genaue Ordnerstruktur des Projekts festlegen und ein erstes Code-Gerüst für das Galerie-Fenster erstellen.

Soll ich Ihnen einen konkreten Aufbau des Python-Codes für das Grundfenster mit Galerie-Ansicht skizzieren?

---

### 🎨 Design Mockups (Stitch)
Die UI-Mockups und das Frontend-Design für den Omarchy-Finder werden in einem Stitch-Projekt verwaltet.

**Stitch Project ID:** `12177506582783201409`

Nutze diese Project ID, um über das Stitch MCP auf die generierten Ansichten (Galerie, Liste, Einstellungen) zuzugreifen.
