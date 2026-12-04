# Prompt: Claude Wrapped

So benutzt du ihn: Öffne diesen Ordner in Claude Code und schreib

> Lies PROMPT.md und bau mein Claude Wrapped. Mein Handle ist @deinname.

Alles ab hier ist die Anweisung an Claude.

---

EINSTELLUNGEN
- HANDLE: der Name aus meiner Nachricht (mit @). Steht keiner drin, frag mich einmal danach.
- SPRACHE: die Sprache meiner Nachricht, im Zweifel Deutsch
- JAHR: aktuelles Jahr

Baue mir mein „Claude Wrapped“: 9 Slides (1080 × 1350 px, PNG) mit meinen echten Claude-Code-Zahlen. Arbeite die vier Schritte der Reihe nach ab und frag nur nach, wenn etwas wirklich nicht geht.

### Schritt 1: Zahlen auswerten

Meine Verläufe liegen als JSONL in `~/.claude/projects/` (Windows: `%USERPROFILE%\.claude\projects\`), auch in Unterordnern (`subagents`). Schreib ein Skript (Python), das die Dateien **zeilenweise** liest. Lade nie ganze Verlaufsdateien in den Chat, die sind riesig. Die Zeitstempel sind UTC (Endung `Z`), rechne sie in meine lokale Zeitzone um. Nimm danach nur Zeilen, deren `timestamp` im JAHR liegt.

Eine Session ist eine Haupt-JSONL-Datei. Dateien im gleichnamigen Ordner (`subagents`) gehören zu dieser Session.

Zuerst automatische Läufe aussortieren, sonst stimmen die Zahlen nicht:
- Ordner von Hintergrund-Tools überspringen (zum Beispiel alles mit `claude-mem-observer` im Namen).
- Sessions überspringen, deren erster Prompt (Leerzeichen am Anfang weggeschnitten) mit `You are a` oder `You are an` beginnt.
- Wenn derselbe Prompt-Anfang (erste 80 Zeichen, Prompt länger als 200 Zeichen) über alle Sessions zusammen öfter als 20 Mal vorkommt, sind das automatische Läufe: diese Sessions raus. Ausnahme: Prompts, die mit `This session is being continued` beginnen. Die zählen nicht als Prompt, aber ihre Session bleibt drin.
- Findest du nichts davon, ist nichts zu tun. Fällt dabei ein großer Teil der Dateien weg, ist das normal.

Dann berechnen:
- **Prompts:** Zeilen mit `type: "user"`, deren `message.content` Text ist (String oder nur Text-Blöcke, kein `tool_result`), ohne `isMeta`, ohne `isSidechain`, nicht aus `subagents`, Text beginnt nicht mit `<` und nicht mit `[Request interrupted`.
- **Minuten:** pro Session alle Zeitstempel der Hauptdatei (ohne `subagents`) sortieren und nur die Abstände unter 15 Minuten zusammenzählen.
- **Tokens:** bei `type: "assistant"` aus `message.usage` die Felder `input_tokens`, `output_tokens`, `cache_creation_input_tokens`, `cache_read_input_tokens` summieren. Jede Antwort nur einmal zählen (Schlüssel `message.id` + `requestId`), Modell `<synthetic>` überspringen. Subagenten zählen mit. Merke dir zusätzlich die Summe nur der `output_tokens`.
- **Top-Modelle:** Anteil an den `output_tokens` je `message.model`, die besten 5, auf ganze Prozent gerundet (die Summe muss nicht 100 ergeben). Namen schön schreiben: Die Zahlen hinter dem Namen sind die Version, eine achtstellige Datumsendung fällt weg (`claude-opus-4-5-20251101` wird „Opus 4.5“, `claude-sonnet-4` wird „Sonnet 4“). Verschiedene Versionen nicht zusammenfassen.
- **Top-Aufgaben:** Zieh dir 150 zufällige Prompts (je auf 200 Zeichen gekürzt) und leite daraus 8 bis 12 Aufgaben-Arten ab, die zu mir passen (zum Beispiel „Websites bauen“, „Bugs jagen“, „Texte schreiben“). Zähle dann per Suchmuster, in wie vielen Prompts jede Art vorkommt (ein Prompt darf in mehreren Arten zählen). Die besten 5, Name höchstens 20 Zeichen und neutral, also ohne Kunden- oder Projektnamen.
- **Nachteule:** Anzahl Prompts zwischen 0 und 5 Uhr, dazu die Stunde mit den meisten Prompts.
- **Meistgesagtes Wort:** häufigstes Wort in meinen Prompts ab 3 Buchstaben, ohne Füllwörter (deutsche und englische Stoppwörter, also Artikel, Pronomen, Hilfsverben und Wörter wie „man“, „bitte“, „mal“, „noch“, „auch“, „hier“, dazu „claude“). Gebeugte Formen nicht zusammenfassen: „mach“ und „machen“ sind zwei Wörter. Dazu der häufigste kurze Prompt (unter 40 Zeichen, mindestens 5 Mal) mit Anzahl, falls es einen gibt.
- **Längste Serie:** meiste Tage am Stück mit mindestens einem Prompt. Dazu der Tag mit den meisten Prompts.
- **Top-Genre:** ein lustiger Begriff aus 1 bis 2 Wörtern, der meine Arbeit trifft (zum Beispiel „Vibe Coding“). Das ist ein Gag, keine Messung.

Speichere alles in `daten.json` und dein Auswertungs-Skript als `auswerten.py` (beide stehen in `.gitignore`, sie bleiben lokal) und zeig mir die Zahlen kurz als Tabelle.

Datenschutz: Schreib keine Kundennamen, Projektnamen, Dateipfade oder Prompt-Inhalte auf die Slides. Wenn das meistgesagte Wort ein Personen-, Kunden- oder Projektname oder etwas Privates ist, nimm das nächste. Der häufigste kurze Prompt kommt nur auf die Slide, wenn er allgemein und harmlos ist, sonst bleibt `wort_extra` leer.

### Schritt 2: Vorlage prüfen

Die Dateien `fx.js`, `base.css` und `build.py` liegen schon in diesem Ordner. Ändere an `fx.js` und `base.css` nichts, das Design ist fertig. Fehlt eine der drei Dateien, sag mir das und hör auf.

### Schritt 3: Zahlen eintragen

Ändere in `build.py` nur den Block `DATA`:
- Trag HANDLE, JAHR und meine Zahlen ein. Zahlen im Format der SPRACHE (Deutsch: `29.412`, `5,9 Milliarden`, kurz `5,9 Mrd.`).
- Die Zeilen mit `_sub` schreibst du neu: ein kurzer, trockener Satz, der die Zahl einordnet und **rechnerisch stimmt**. Beispiele: Minuten in Tage umgerechnet (unter 24 Stunden in Stunden). Bei Tokens, wie wenig davon Claude selbst geschrieben hat (Output-Tokens). Bei der Nachteule meine stärkste Stunde. Bei der Serie mein stärkster Tag.
- `modelle`: bis zu 5 Einträge mit Prozent. `modell1_sub` passend zum ersten Modell.
- `wort` ist das meistgesagte Wort, `wort_extra` der häufigste kurze Prompt (oder leer lassen: `""`).
- Ist SPRACHE nicht Deutsch, übersetze auch alle Texte unter `"t"`.
- Schreib `&` in Texten als `&amp;`. Benutze keine Gedankenstriche.

### Schritt 4: Rendern und prüfen

Führe `python3 build.py` aus (Windows: `python build.py`). Fertig ist es, wenn neun Zeilen `ok ...` erscheinen und in `out/` neun PNGs liegen.

Sieh dir danach **jedes** der neun Bilder an. Wenn Text über den Rand läuft, sich etwas überlappt oder eine Zeile hässlich umbricht, kürze den Text in `DATA` und rendere neu. Fehlt Chrome, sag mir, welchen Browser ich installieren soll.

Zum Schluss: Sag mir in drei Sätzen, wo die Bilder liegen und welche zwei Zahlen dich am meisten überrascht haben.

Regeln fürs Design: kein Logo und kein Name von Spotify oder Anthropic auf den Slides.
