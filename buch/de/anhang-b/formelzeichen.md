# Formelzeichen zu Anhang B

**Konvention aus Kapitel 3 und 4.** In Textmodellen stehen die Positionsvektoren als **Zeilen** in der Eingabematrix $X$. Wird ein einzelner Vektor als Spalte eingeführt, kennzeichnet $\mathbf{x}_i^{\mathsf T}$ seine Zeilenform. In den lokalen Formeln B.1, B.2 und B.5 sind $x$ bzw. $x_t$ bereits als Zeilen definiert; sie werden dort nicht erneut transponiert. Kapitel 4 verwendet im GPT-2-Block $X$ für den Eingang, $H$ für den Zwischenstand nach der ersten Residualaddition und $Y$ für den Blockausgang. Die Schwellenfunktion $H(a)$ in B.1 und B.2 ist nur lokal definiert und kein Blockzwischenstand.

| Zeichen | Bedeutung und Form |
|---|---|
| $n$, $i,j$, $d_{\mathrm{model}}$ | Anzahl der Tokenpositionen, Positionsindizes, Merkmalsbreite des Modellstroms. In der Attention ist $i$ das Ziel, $j$ die beitragende Position. |
| $X$, $X_{\mathrm{enc}},X_{\mathrm{dec}}$ | Text: $X\in\mathbb R^{n\times d_{\mathrm{model}}}$. Bei Kreuzaufmerksamkeit sind die beiden Positionszahlen unabhängig, die Spaltenbreite ist im Lehrschema gleich. Bild: $X$ ist in B.3 ausdrücklich ein Feld Höhe × Breite × Eingabekanäle. |
| $W_Q,W_K,W_V$ | Gelernte Projektionen je Kopf. $W_Q,W_K\in\mathbb R^{d_{\mathrm{model}}\times d_k}$, $W_V\in\mathbb R^{d_{\mathrm{model}}\times d_v}$. $d_k$ ist die gemeinsame Breite von Query und Key, $d_v$ die Breite eines Value. |
| $Q,K,V$ | Abfragen, Schlüssel und Informationsvektoren als Zeilen. Bei Self-Attention kommen alle aus $X$; bei Cross-Attention kommen $Q$ von der Zielseite und $K,V$ von der Quellseite. |
| $S,M,A,Z$ | Skalierte Attention-Logits $S=QK^{\mathsf T}/\sqrt{d_k}$, additive Maske $M$, Gewichte $A=\operatorname{softmax}_{\mathrm{zeilen}}(S+M)$ und Kontextmatrix $Z=AV$. $S,M,A$ haben Form Zielpositionen × Beitragspositionen, $Z$ Zielpositionen × $d_v$. Jede gültige Zeile hat mindestens einen erlaubten Eintrag. |
| $s_{i-1},h_j,W_s,W_h,w_a$ | In B.6 zwei Zustandszeilen aus Dekodierer und Kodierer, zwei Projektionen auf dieselbe Zwischenbreite $m$ und eine Ausgabespalte der Höhe $m$. Die additive Attention-Bewertung ist ein Skalar. |
| $W_O$ | Ausgabeprojektion. Verkettet man mehrere Kopfausgaben, ist die Eingangsbreite von $W_O$ die Summe ihrer Wertebreiten, die Ausgangsbreite $d_{\mathrm{model}}$. |
| $d,m,d_{\mathrm{out}}$ | Je nach Beispiel Eingabebreite, Breite der verborgenen Schicht bzw. des Zustands, Ausgabebreite. Kein globaler Zahlenwert. |
| $W,W_1,W_2,b,b_1,b_2,\phi,H(a),\hat y$ | In B.1 und B.2 Gewichte, additive Parameter (Bias), elementweise Aktivierung, harte Schwelle und XOR-Entscheidung. $h_1,h_2$ sind in diesem Beispiel skalare Zwischenergebnisse. |
| $w_{ij}=(W_1)_{ij}$ | Eingangsgewichte der verborgenen MLP-Schicht in B.2: Zeile $i$ bezeichnet die Eingabe, Spalte $j$ das Neuron. |
| $z,h,y,\hat y$ | In B.1 ist $z$ die gewichtete Summe einschließlich Bias. In B.2 ist $h=(h_1,h_2)$ die aktivierte Zeile der verborgenen Schicht. $W_1$ hat die Form $2\times2$, $W_2$ die Form $2\times1$. Im XOR-Beispiel ist $\hat y$ die binäre Ausgabe, im allgemeinen MLP ist $y$ die Ausgabe vor einer möglichen Klassenschwelle. |
| $w_1,w_2,\eta$ | Einzelgewichte der Spalte $W$ am Zweieingangsneuron und Lernrate des demonstrierten Perzeptronschritts. |
| $H_{\mathrm{img}},W_{\mathrm{img}},c_{\mathrm{in}},c_{\mathrm{out}},k_h,k_w$ | Bildhöhe, Bildbreite, Kanalzahlen und räumliche Filtergröße in B.3. $i,j$ sind dort Bildindizes, $a,v$ lokale Versätze, $c,o$ Ein- und Ausgabekanal. $W_{a,v,c,o}$ und $b_o$ sind Filterparameter. |
| $F(X),Y$ | In B.4 Residualzweig und dazu formgleiche Ausgabe $Y=X+F(X)$. |
| $t,x_t,h_t,W_x,W_h$ | Folgenposition, Eingabe- und verborgene Zustandszeile sowie Eingabe- und Rekurrenzgewicht. $t$ bezeichnet eine Position, keinen Optimierungsschritt. In der Offline-SSM-Animation steht $h_t$ aus Platzgründen für ihren *skalaren* Lehrzustand, entsprechend $s_t$ im Text bei $m=1$. |
| $c_t,\tilde c_t,f_t,i_t,o_t,\tilde h_t,z_t,r_t$ | LSTM-Zellzustand, Zellkandidat und Vergessens-, Eingabe- und Ausgabetor; GRU-Zustandskandidat, Aktualisierungs- und Rücksetztor. In B.5 sind dies jeweils Zeilen der Breite $m$. |
| $\sigma,\tanh,\odot$ | Sigmoid, Hyperbeltangens, elementweise Multiplikation. In B.5 wirken die Funktionen komponentenweise. |
| $e,k,W_{\mathrm{route}},\mathcal E_i,g_{ij},\mathrm{FFN}_j$ | In B.8 Gesamt- und Auswahlzahl der Experten, Verteilerprojektion, Indexmenge der Auswahl, skalares Mischgewicht und Expertennetz. Dieses $k$ ist nicht $d_k$. |
| $u_t,s_t,F_t,G_t,R_t,y_t$ | Einkanaliges SSM-Lehrschema B.9. Im skalaren Beispiel ist $a_t$ der Faktor für den bisherigen Zustand und $b_t$ der Faktor für das neue Signal. Eingabe und Ausgabe skalar; $s_t$ ist eine Spalte mit $m$ Einträgen, $F_t,G_t,R_t$ haben Form $m\times m$, $m\times1$, $1\times m$. $F_t$ ist nicht der CNN-Residualzweig $F(X)$. |
