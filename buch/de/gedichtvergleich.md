# Qwen 4 – Gedichtvergleich

### Was ändert sich mit Qwen 4?

In der zweiten Rechercherunde lag die Antwort schon vor. Gleich zu Beginn des Aufsatzes von Rolf Selbmann stehen die beiden gesuchten Jahreszahlen für *Astern*. Das Gedicht entstand **1935** und erschien erstmals **1936**. Warum lieferte der Agent nach zehn Runden trotzdem keine Antwort?

Am 15. Dezember 2026 wiederholten wir die neun Versuche mit `qwen4:35b-a3b-q4_K_M` unter CachyOS und Ollama auf einem Rechner mit einer GeForce RTX 4090 (24 GB). Gedichte, Kernfragen, Temperatur 0 und die Einstellung *Thinking Medium* blieben gleich. Als Vergleich dienen die oben beschriebenen Läufe mit `qwen3.8:27b-q4_K_M`.[^quelle-8-12]

**Wie viel Platz bleibt für die Antwort?** Beim ersten A1-Lauf belegten 202 Eingabetoken und 3.892 generierte Token fast das gesamte Kontextfenster von 4.096 Token. Nach 42,65 Sekunden meldete Ollama `length`. Das Feld für die sichtbare Antwort war leer. Für die folgenden Läufe erhöhten wir das Kontextfenster auf 16.384 Token. Die direkten Antworten durften bis zu 12.288 Token umfassen, die einzelnen Agentenrunden jeweils bis zu 4.096. Die von Ollama gezählten generierten Token schließen den Denkprozess ein.

**Wo liegt das geladene Modell?** Beim erfolgreichen A1-Lauf meldete Ollama für das geladene Modell 33,17 GiB, davon 20,00 GiB im Grafikspeicher. Die Anzeige `40%/60% CPU/GPU` beschreibt die Speicherverteilung. Aus ihr lässt sich nicht ablesen, welchen Anteil der Rechenarbeit die GPU erledigt hat. Die Generierungsrate betrug 105,05 Token/s.

#### Was leisten die Modelle mit und ohne Quellen?

| Versuch | Qwen 3.8 | Qwen 4 | Beobachtung bei Qwen 4 |
|---|---:|---:|---|
| A1 · *Mondnacht* ohne Quelle | 54,67 s | 94,80 s | 1837 unter Vorbehalt genannt, Eichendorffs Todesjahr mit 1835 statt 1857 angegeben |
| A2 · mit Textquelle | 36,16 s | 89,07 s | 1837 korrekt aus der Quelle übernommen |
| B1 · *Astern* ohne Quelle | 82,74 s | 110,52 s | Gedicht fälschlich dem Frühwerk von 1912 bis 1917 zugeordnet |
| B2 · mit Zusammenfassungen | 59,48 s | 63,78 s | Entstehung 1935 und Erstdruck 1936 richtig unterschieden |

Die Zeiten umfassen unterschiedlich lange Ausgaben. Bei B1 brach Qwen 3.8 am Tokenlimit ab. Bei B2 erzeugte Qwen 4 insgesamt 6.880 Token, Qwen 3.8 dagegen 2.695. Beide übernahmen die richtigen Jahreszahlen aus dem bereitgestellten Material. Aus diesen Einzelläufen lässt sich keine allgemeine Rangfolge der Modelle ableiten.

**Wie genau liest das Modell?** In B1 machte Qwen 4 aus Benns „schwälende Tage“ die Formulierung „schwelende Tage“ und entwickelte daraus eine medizinische Deutung mit Fieber und Entzündung. In B2 zitierte es das Wort korrekt und hielt an der Deutung fest. Die abweichende Schreibweise allein erklärt die Lesart also nicht. Wer die Interpretation prüft, sollte zwei Fragen auseinanderhalten. Ist das Zitat wortgetreu? Welche weiteren Textstellen stützen die Deutung?

Ein weiteres Beispiel betrifft die Sprache der Antwort. In B2 wechselte Qwen 4 innerhalb eines deutschen Satzes zu den chinesischen Schriftzeichen „因果“ für Ursache und Wirkung. Solche Sprachwechsel und die korrekte Wiedergabe historischer Daten bewerten wir getrennt.

#### Wann beendet der Agent seine Suche?

| Versuch | Rundenlimit bei Qwen 4 | Aufrufe Qwen 3.8 | Aufrufe Qwen 4 | Zeit Qwen 4 |
|---|---:|---:|---:|---:|
| A3 · Wikipedia-Suche | 4 | 4 | 8 | 16,16 s |
| A3.2 · zusätzlich Artikel lesen | 6 | 4 | 12 | 21,98 s |
| B3 · Wikipedia zu *Astern* | 8 | 12 | 13 | 33,67 s |
| B3.2 · zusätzlich Crossref | 8 | 16 | 15 | 36,62 s |
| B3.3 · zusätzlich PDF lesen | 10 | 4 | 20 | 74,52 s |

Eine Modellantwort kann mehrere Werkzeugaufrufe enthalten. In **allen fünf Agentenläufen** forderte Qwen 4 noch in der letzten erlaubten Runde Werkzeuge an. Das Python-Programm führte diese Aufrufe aus und beendete die Schleife. Es sah keinen weiteren Durchlauf für eine Schlussantwort vor. Die Zeiten in der letzten Spalte enden deshalb mit der Recherche.

- **B3 – Kontextverbrauch.** Der Agent rief unter dem Titel *Astern* einen botanischen Artikel ab. Allein dieser Auszug umfasste 12.000 Zeichen. In Runde 6 füllten 15.591 Eingabetoken und 793 generierte Token das gesamte Kontextfenster. Das Limit dieser einzelnen Modellantwort und das spätere Ende der Schleife nach acht Runden sind zwei verschiedene Ereignisse.
- **B3.2 – Werkzeugwahl.** Crossref lieferte den passenden Aufsatztitel und die DOI. Der Agent übergab die DOI-Adresse an ein Werkzeug, das einen Wikipedia-Artikeltitel erwartet. Der Fehler HTTP 429 kam daher von der Wikipedia-Schnittstelle. Über die Erreichbarkeit des Verlags sagt er nichts aus.
- **B3.3 – Auswertung.** Beide Modelle wählten in Runde 2 das richtige PDF-Werkzeug. Es extrahierte 34.026 Zeichen und übergab die ersten 22.000, einschließlich der Datierung. Qwen 3.8 schloss die Aufgabe nach vier Werkzeugaufrufen in 102,84 Sekunden korrekt ab. Qwen 4 suchte nach dem PDF-Abruf unter anderem erneut nach der Pflanzengattung. Die kürzere Laufzeit von 74,52 Sekunden umfasst keine fertige Interpretation.

**Was ergab eine gesonderte Schlussfrage?** Für A3 und A3.2 übergaben wir die gespeicherten Rechercheprotokolle erneut an Qwen 4, diesmal ohne Werkzeuge. Beide Antworten nannten 1837. Erst die Auswertung mit dem Artikeltext in A3.2 gab die drei jambischen Hebungen korrekt wieder. In A1, A2 und der Nachauswertung von A3 hatte das Modell vier angegeben. Für B3 entfernten wir den botanischen Artikeltext und kürzten die übrigen Artikel auf höchstens 5.000 Zeichen. Qwen 4 ließ das Erstdruckjahr offen. Die drei Zusatzläufe dauerten 52,22 s, 53,20 s und 94,79 s. Sie zählen nicht als selbstständige Abschlüsse.

**Folgerung für die Praxis.** Beim Entwurf eines Agenten lohnt es sich, Zeit und Kontext für einen letzten Durchlauf ohne Werkzeuge zu reservieren. Dann kann das Modell die gefundenen Belege auswerten und offene Fragen benennen. Für die Bewertung sollten wir getrennt erfassen, ob der Agent die Quelle gefunden, die entscheidende Passage erhalten und daraus eine zutreffende Antwort formuliert hat.
