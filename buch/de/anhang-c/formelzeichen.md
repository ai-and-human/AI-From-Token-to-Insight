# Anhang C: Formelzeichen

| Zeichen | Bedeutung und Geltungsbereich |
|---|---|
| $X$ | Eingabematrix eines Transformer-Blocks; eine Zeile pro Eingabeposition. In C.2 steht eine Position für einen Patch; im Buchbeispiel hat $X$ zwei Zeilen und zwei Merkmale. |
| $W$ | Gemeinsame Patch-Projektion in C.2; im Lehrbeispiel $4\times2$. |
| $P$, $PW$ | In C.2 enthält jede Zeile von $P$ die Pixelwerte eines Patches. Nach Addition der Positionsvektoren zu $PW$ erhalten wir $X$. |
| $B,T$ | In C.6 stehen die Zeilen von $B$ für Bildpositionen und die von $T$ für Textpositionen. Die Anfragen stammen aus dem Bild. |
| $W_Q,W_K,W_V$ | Projektionsgewichte wie in Kapitel 3; bei Self-Attention werden $Q=XW_Q$, $K=XW_K$, $V=XW_V$ aus demselben $X$ gebildet. Bei Cross-Attention liegen Abfragen und Schlüssel/Werte auf verschiedenen Folgen. |
| $Q,K,V$ | Abfragen, Schlüssel und Werte. $Q$ und $K$ haben dieselbe Merkmalsbreite $d_k$ je Kopf; ihre Zeilenzahlen dürfen bei Cross-Attention verschieden sein. $K$ und $V$ teilen dieselben Quellpositionen. |
| $\mu,\sigma,\varepsilon$ | Im VAE: Mittelwert, Standardabweichung und standardnormaler Zufallswert je latenter Koordinate. In der Diffusionsformel bezeichnet $\varepsilon$ das zugesetzte Rauschen. |
| $z$ | Lokaler Name für einen latenten Wert oder Code; in der Flow-Demo eine einzige Koordinate. Nicht die Attention-Ausgabematrix $Z$ aus Kapitel 3. |
| $G,D$ | Generator und Diskriminator im GAN. |
| $x_0,x_t,\bar\alpha_t,t$ | Ausgangswert, verrauschter Wert, kumulatives Produkt der Signal-Faktoren im DDPM-Rauschplan und diskreter Schritt. In der Flow-Demo steht $t$ dagegen für kontinuierliche Zeit auf $[0,1]$. |
| $\Delta t,v$ | Zeitschritt und Geschwindigkeit im Euler-Lehrbeispiel. |
