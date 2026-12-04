# Claude Wrapped

Dein Jahr mit Claude Code als Slideshow: 9 fertige Bilder (1080 × 1350) mit deinen echten Zahlen.
Minuten, Tokens, Top-Modelle, Top-Aufgaben, Nacht-Prompts, meistgesagtes Wort, längste Serie und eine Übersichtskarte.

<p>
  <img src="beispiel/01-cover.png" width="32%" alt="Cover">
  <img src="beispiel/07-wort.png" width="32%" alt="Meistgesagtes Wort">
  <img src="beispiel/09-uebersicht.png" width="32%" alt="Übersicht">
</p>

Alle neun Beispielbilder liegen im Ordner [`beispiel`](beispiel).

## So geht's

1. **Repo herunterladen.** Oben auf „Code“ und „Download ZIP“ klicken und entpacken, oder:
   ```bash
   git clone https://github.com/Hnrypr/claude-wrapped.git
   ```
2. **Den Ordner in Claude Code öffnen** (Desktop-App, Reiter „Code“, oder `claude` im Terminal).
3. **Diesen Satz schicken**, mit deinem Namen:
   ```text
   Lies PROMPT.md und bau mein Claude Wrapped. Mein Handle ist @deinname.
   ```

Nach ein paar Minuten liegen die neun Bilder im Ordner `out`.

## Das brauchst du

- Claude Code. Der normale Chat auf claude.ai reicht nicht, weil Claude dafür deine lokalen Verläufe lesen muss.
- Python 3
- Google Chrome, Edge, Brave oder Chromium (macht die Bilder)
- Internet, nur für die Schriften

Getestet auf macOS. Windows und Linux sind vorbereitet, aber nicht getestet.

## Was passiert mit meinen Daten?

Nichts verlässt deinen Rechner. Claude Code speichert deine Verläufe lokal unter `~/.claude/projects/`.
Der Prompt lässt Claude diese Dateien auswerten und die Zahlen in `build.py` eintragen.
Auf den Bildern stehen nur Zahlen und allgemeine Begriffe, keine Projektnamen, Dateipfade oder Prompt-Inhalte.
Schau die Bilder trotzdem einmal durch, bevor du sie postest.

## Gut zu wissen

- **Die Zahlen sind eher zu niedrig.** Claude Code löscht alte Verläufe nach einiger Zeit. Was weg ist, kann nicht gezählt werden.
- **Die Minuten sind eine Schätzung.** Gezählt wird die Zeit zwischen zwei Nachrichten, solange die Pause unter 15 Minuten liegt.
- **Texte anpassen:** Alle Zahlen und Sätze stehen oben in `build.py` im Block `DATA`. Ändern, dann `python3 build.py` ausführen.
- **Andere Sprache:** Schreib den Satz aus Schritt 3 in deiner Sprache, Claude übersetzt die Slides mit.
- **Kein Browser gefunden?** Pfad setzen und neu starten: `CHROME="/pfad/zu/chrome" python3 build.py`

## Dateien

| Datei | Wofür |
|---|---|
| `PROMPT.md` | Die Anweisung an Claude |
| `build.py` | Baut die neun Slides und rendert sie als PNG |
| `fx.js` | Marmor-Verlauf, Ringe und Korn |
| `base.css` | Schriften und Grundlayout |
| `beispiel/` | So sieht das Ergebnis aus |

## Hinweis

Inoffizielles Spaßprojekt. Nicht verbunden mit Anthropic oder Spotify und von keinem der beiden unterstützt.
Die Bilder enthalten bewusst kein Logo der beiden.

## Von

Henry Prill, [madebyprill.com](https://www.madebyprill.com), Instagram [@made.by.prill](https://www.instagram.com/made.by.prill/).
Wenn du dein Wrapped postest, markier mich gern.

Lizenz: [MIT](LICENSE)
