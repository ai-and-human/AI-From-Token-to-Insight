#!/usr/bin/env python3
"""Sinusförmige Positionskodierung für Kapitel 3 des Lehrbuchs LLM.

Zweck
-----
Vergleich der ersten vier Komponenten einer festen Positionskodierung bei
d = 4. Zwei Panels zeigen das schnelle Sinus-/Cosinuspaar und das langsame
Paar für Tokenpositionen r = 0 bis 20 auf derselben Werteskala. Markierungen
stehen an ganzzahligen Tokenpositionen; die fein aufgelösten Linien machen
den Verlauf der zugrunde liegenden Funktionen sichtbar. Beide x-Achsen
zeigen einheitlich die Tokenposition r. Eine zweite Beschriftungszeile
nennt das Winkelargument: links r (rad), rechts r/100 (rad). Die Einheit
steht getrennt in Klammern, um sie vom Positionssymbol zu unterscheiden.
Unter den Legenden wird r als Positionsnummer des Tokens (beginnend bei 0)
erklärt. Der Bogenmaß-Hinweis erinnert daran, dass 360 Grad genau 2*pi
Radiant entsprechen.

Ein kleines Zusatzdiagramm im rechten Panel zeigt dieselben langsamen
Komponenten für r = 0 bis 2000. Der Positionsbereich ist damit 100-mal so
groß wie im Hauptdiagramm; die Komponentenwerte werden nicht skaliert.
Der Einschub verwendet tatsächliche Positionszahlen und keine Tokenmarker.

Entstehung und Quelle
--------------------
Eigene Berechnung der Werte mit NumPy und Darstellung mit Matplotlib;
keine importierten Messdaten. Formeln nach Vaswani et al. (2017),
"Attention Is All You Need", Abschnitt 3.5 "Positional Encoding":
https://arxiv.org/abs/1706.03762

Für d = 4 ergeben sich p_{r,0} = sin(r), p_{r,1} = cos(r),
p_{r,2} = sin(r / 100) und p_{r,3} = cos(r / 100).
Die Argumente der Winkelfunktionen werden im Bogenmaß angegeben.

Aufruf
------
python 03-positionskodierung.py          # SVG neben diesem Skript
python 03-positionskodierung.py --png    # zusätzlich PNG zur Vorschau

Abhängigkeiten: NumPy und Matplotlib.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, MultipleLocator
import numpy as np


def positional_components(positions: np.ndarray) -> np.ndarray:
    """Return all four positional components as columns, for d = 4."""
    positions = np.asarray(positions, dtype=float)
    return np.column_stack(
        (
            np.sin(positions),
            np.cos(positions),
            np.sin(positions / 100.0),
            np.cos(positions / 100.0),
        )
    )


def german_tick(value: float, _position: int) -> str:
    """Use a decimal comma and a typographic minus on the value axis."""
    return f"{value:g}".replace(".", ",").replace("-", "−")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--png", action="store_true", help="Zusätzlich eine PNG-Vorschau erzeugen."
    )
    args = parser.parse_args()

    # Verify the stated numerical example; reference values are rounded.
    expected_at_one = np.array(
        [0.841470985, 0.540302306, 0.009999833, 0.999950000]
    )
    calculated_at_one = positional_components(np.array([1.0]))[0]
    np.testing.assert_allclose(
        calculated_at_one, expected_at_one, rtol=0.0, atol=5e-10
    )

    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "font.size": 10.5,
            "mathtext.fontset": "dejavusans",
            "axes.titlesize": 11,
            "axes.labelsize": 10.5,
            "xtick.labelsize": 10,
            "ytick.labelsize": 10,
            "legend.fontsize": 10,
            "axes.edgecolor": "#6B7280",
            "axes.linewidth": 0.7,
            "text.color": "#20252B",
            "axes.labelcolor": "#20252B",
            "xtick.color": "#454C55",
            "ytick.color": "#454C55",
            "figure.facecolor": "white",
            "axes.facecolor": "white",
            "savefig.facecolor": "white",
            "svg.fonttype": "none",
            "svg.hashsalt": "llm-lehrbuch-positionskodierung-d4",
        }
    )

    positions = np.linspace(0.0, 20.0, 1001)
    components = positional_components(positions)
    figure, axes = plt.subplots(1, 2, figsize=(10.0, 5.3), sharey=True)
    figure.subplots_adjust(left=0.075, right=0.985, bottom=0.43, top=0.90, wspace=0.18)

    blue, orange = "#23618A", "#C87525"
    panel_specs = (
        (
            axes[0], 0, 1, "Komponenten 0 und 1",
            r"p_{r,0}=\sin(r)", r"p_{r,1}=\cos(r)",
            r"r",
        ),
        (
            axes[1],
            2,
            3,
            "Komponenten 2 und 3",
            r"p_{r,2}=\sin(r/100)",
            r"p_{r,3}=\cos(r/100)",
            r"r/100",
        ),
    )

    for axis, first, second, title, first_label, second_label, angle_label in panel_specs:
        axis.plot(
            positions,
            components[:, first],
            color=blue,
            linewidth=1.8,
            marker="o",
            markersize=3.3,
            markevery=50,
            label=f"${first_label}$",
        )
        axis.plot(
            positions,
            components[:, second],
            color=orange,
            linewidth=1.8,
            linestyle=(0, (4, 2)),
            marker="s",
            markersize=3.0,
            markevery=50,
            label=f"${second_label}$",
        )
        axis.set_title(title, loc="left", pad=10, fontweight="semibold")
        # Both panels share the position axis; angle units are separate text.
        axis.set_xlabel(
            f"Tokenposition $r$\nWinkel: ${angle_label}$ (rad)",
            labelpad=6, linespacing=1.5,
        )
        axis.set_xlim(0, 20)
        axis.set_ylim(-1.1, 1.1)
        axis.set_xticks(np.arange(0, 21, 2))
        axis.xaxis.set_minor_locator(MultipleLocator(1))
        axis.set_yticks([-1, -0.5, 0, 0.5, 1])
        axis.yaxis.set_major_formatter(FuncFormatter(german_tick))
        axis.tick_params(axis="both", length=3.5, width=0.7)
        axis.tick_params(axis="x", which="minor", length=2, width=0.55)
        axis.grid(axis="y", color="#E5E7EB", linewidth=0.65)
        axis.set_axisbelow(True)
        axis.spines["top"].set_visible(False)
        axis.spines["right"].set_visible(False)
        axis.legend(
            loc="upper center",
            bbox_to_anchor=(0.5, -0.40),
            ncol=2,
            frameon=False,
            borderaxespad=0,
            handlelength=2.0,
            handletextpad=0.6,
            columnspacing=1.25,
        )

    axes[0].set_ylabel("Komponentenwert", labelpad=8)
    # Keep the second scale directly readable without changing its limits.
    axes[1].tick_params(axis="y", labelleft=True)

    # Extend the position domain, while keeping the functions and amplitudes.
    extended_positions = np.linspace(0.0, 2000.0, 2001)
    extended_components = positional_components(extended_positions)
    # At 100 times the position, the slow pair matches the fast pair.
    np.testing.assert_allclose(
        positional_components(100.0 * positions)[:, 2:4],
        components[:, 0:2], rtol=0.0, atol=1e-13,
    )
    inset = axes[1].inset_axes([0.24, 0.13, 0.72, 0.30], zorder=5)
    inset.plot(
        extended_positions, extended_components[:, 2],
        color=blue, linewidth=1.2,
    )
    inset.plot(
        extended_positions, extended_components[:, 3],
        color=orange, linewidth=1.2, linestyle=(0, (4, 2)),
    )
    inset.set_xlim(0, 2000)
    inset.set_ylim(-1.1, 1.1)
    inset.set_xticks([0, 1000, 2000])
    inset.set_yticks([-1, 0, 1])
    inset.yaxis.set_major_formatter(FuncFormatter(german_tick))
    inset.tick_params(axis="both", labelsize=8.5, length=2, width=0.5, pad=2)
    inset.set_title("Tokenposition $r$ · Bereich ×100", fontsize=9, pad=4)
    inset.grid(axis="y", color="#E5E7EB", linewidth=0.5)
    inset.set_axisbelow(True)
    for spine in inset.spines.values():
        spine.set_color("#9CA3AF")
        spine.set_linewidth(0.6)

    figure.text(
        0.5, 0.145,
        "$r$ = Positionsnummer des Tokens (0, 1, 2, …)",
        ha="center", va="center", fontsize=11,
    )
    figure.text(
        0.5, 0.06,
        r"Bogenmaß (Radiant): $360^\circ = 2\pi\,\mathrm{rad} \approx 6{,}283\,\mathrm{rad}$",
        ha="center", va="center", fontsize=11,
    )

    output_stem = Path(__file__).resolve().with_suffix("")
    svg_path = output_stem.with_suffix(".svg")
    figure.savefig(
        svg_path,
        metadata={
            "Title": "Sinusförmige Positionskodierung bei d = 4",
            "Description": (
                "Eigene Berechnung nach Vaswani et al. (2017), "
                "Attention Is All You Need, Abschnitt 3.5. "
                "https://arxiv.org/abs/1706.03762. "
                "Beide x-Achsen: Tokenposition r von 0 bis 20. "
                "r ist die Positionsnummer des Tokens. "
                "Winkelargument links r (rad), rechts r/100 (rad); "
                "die Einheit steht getrennt in Klammern. "
                "360 Grad = 2*pi Radiant. "
                "Einschub rechts: dieselben Komponenten 2 und 3 für "
                "Tokenpositionen 0 bis 2000, also ein 100-mal größerer "
                "Positionsbereich, ohne Amplitudenskalierung oder Tokenmarker."
            ),
            "Date": None,
        },
    )
    output_paths = [svg_path]
    if args.png:
        png_path = output_stem.with_suffix(".png")
        figure.savefig(png_path, dpi=180)
        output_paths.append(png_path)
    plt.close(figure)

    print("Geprüfte Komponenten bei r=1:", calculated_at_one)
    for path in output_paths:
        print(f"{path} ({path.stat().st_size:,} Bytes)")


if __name__ == "__main__":
    main()
