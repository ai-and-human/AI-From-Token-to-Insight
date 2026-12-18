#!/usr/bin/env python3
"""Matrix-mal-Vektor für Abschnitt 3.2 des Lehrbuchs LLM.

Zweck und Entstehung
-------------------
Eigene Darstellung frei gewählter mathematischer Lehrwerte. Links streckt
S = diag(2, 0.5) die x-Koordinate und staucht die y-Koordinate. Rechts dreht
R = [[0, -1], [1, 0]] denselben Vektor um 90 Grad gegen den Uhrzeigersinn.
Beide Bilder verwenden dieselben Achsengrenzen und einen gleichen Maßstab
für x und y. Keine importierten Messdaten oder Fremdbilder.

Aufruf
------
python 03-matrix-vektor.py          # SVG neben diesem Skript
python 03-matrix-vektor.py --png    # zusätzlich PNG zur Vorschau

Abhängigkeiten: NumPy und Matplotlib.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.colors import to_rgba
from matplotlib.patches import FancyArrowPatch, Polygon
from matplotlib.ticker import FuncFormatter, MultipleLocator
import numpy as np


def german_tick(value: float, _position: int) -> str:
    """Dezimalkomma und typografisches Minus für die Achsen."""
    return f"{value:g}".replace(".", ",").replace("-", "−")


def vector_arrow(axis: plt.Axes, endpoint: np.ndarray, color: str) -> None:
    """Vektor vom Ursprung zum berechneten Endpunkt zeichnen."""
    axis.add_patch(
        FancyArrowPatch(
            (0.0, 0.0), tuple(endpoint),
            arrowstyle="-|>", mutation_scale=16, linewidth=2.4,
            color=color, shrinkA=0, shrinkB=0, zorder=4,
        )
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--png", action="store_true", help="Auch PNG erzeugen.")
    args = parser.parse_args()

    u = np.array([1.0, 1.0])
    scaling = np.diag([2.0, 0.5])
    rotation = np.array([[0.0, -1.0], [1.0, 0.0]])
    scaled = scaling @ u
    rotated = rotation @ u
    np.testing.assert_allclose(scaled, [2.0, 0.5], rtol=0, atol=1e-12)
    np.testing.assert_allclose(rotated, [-1.0, 1.0], rtol=0, atol=1e-12)
    np.testing.assert_allclose(np.linalg.norm(rotated), np.linalg.norm(u))

    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "font.size": 11,
            "mathtext.fontset": "dejavusans",
            "axes.titlesize": 12,
            "xtick.labelsize": 10,
            "ytick.labelsize": 10,
            "axes.edgecolor": "#6B7280",
            "text.color": "#20252B",
            "axes.labelcolor": "#20252B",
            "xtick.color": "#454C55",
            "ytick.color": "#454C55",
            "figure.facecolor": "white",
            "axes.facecolor": "white",
            "savefig.facecolor": "white",
            "svg.fonttype": "none",
            "svg.hashsalt": "llm-lehrbuch-matrix-vektor-3-2",
        }
    )

    blue, orange = "#23618A", "#C87525"
    figure, axes = plt.subplots(1, 2, figsize=(10.4, 4.2))
    figure.subplots_adjust(left=0.055, right=0.985, bottom=0.13, top=0.78, wspace=0.18)

    for axis in axes:
        axis.set_xlim(-1.6, 2.6)
        axis.set_ylim(-0.55, 1.85)
        axis.set_aspect("equal", adjustable="box")
        axis.set_xticks([-1, 0, 1, 2])
        axis.set_yticks([0, 0.5, 1, 1.5])
        axis.xaxis.set_minor_locator(MultipleLocator(0.5))
        axis.xaxis.set_major_formatter(FuncFormatter(german_tick))
        axis.yaxis.set_major_formatter(FuncFormatter(german_tick))
        axis.grid(which="major", color="#E5E7EB", linewidth=0.6)
        axis.grid(which="minor", color="#F0F1F3", linewidth=0.5)
        axis.set_axisbelow(True)
        for spine in axis.spines.values():
            spine.set_visible(False)
        axis.tick_params(axis="both", which="both", length=0, pad=4)
        axis.axhline(0, color="#9CA3AF", linewidth=0.85, zorder=2)
        axis.axvline(0, color="#9CA3AF", linewidth=0.85, zorder=2)
        axis.text(2.58, -0.10, "x", ha="right", va="top", color="#454C55")
        axis.text(0.10, 1.82, "y", ha="left", va="top", color="#454C55")
        axis.plot(0, 0, "o", color="#454C55", markersize=3.2, zorder=5)
        vector_arrow(axis, u, blue)
        axis.annotate(
            "u = (1, 1)", xy=u, xytext=(0, 10), textcoords="offset points",
            ha="center", va="bottom", color=blue, fontweight="semibold",
        )

    # The two faint rectangles connect the coordinate changes to a shape.
    unit_square = np.array([[0, 0], [1, 0], [1, 1], [0, 1]])
    for polygon, color, linestyle in (
        (unit_square, blue, (0, (4, 3))),
        (unit_square @ scaling.T, orange, "solid"),
    ):
        axes[0].add_patch(
            Polygon(
                polygon, closed=True, facecolor=to_rgba(color, 0.07),
                edgecolor=to_rgba(color, 0.55), linewidth=1.1,
                linestyle=linestyle, zorder=1,
            )
        )
    vector_arrow(axes[0], scaled, orange)
    axes[0].annotate(
        "Su = (2, 0,5)", xy=scaled, xytext=(-2, 10), textcoords="offset points",
        ha="right", va="bottom", color=orange, fontweight="semibold",
    )
    axes[0].set_title("Strecken und Stauchen", loc="left", pad=38, fontweight="semibold")
    axes[0].text(
        0, 1.08, "x doppelt, y halbiert", transform=axes[0].transAxes,
        ha="left", va="bottom", color="#454C55", fontsize=10.5,
    )

    vector_arrow(axes[1], rotated, orange)
    axes[1].annotate(
        "Ru = (−1, 1)", xy=rotated, xytext=(0, 10), textcoords="offset points",
        ha="center", va="bottom", color=orange, fontweight="semibold",
    )
    angles = np.linspace(np.pi / 4, 3 * np.pi / 4, 80)
    radius = 0.57
    arc = np.column_stack((radius * np.cos(angles), radius * np.sin(angles)))
    axes[1].plot(arc[:, 0], arc[:, 1], color="#737B86", linewidth=1, zorder=3)
    axes[1].add_patch(
        FancyArrowPatch(
            tuple(arc[-5]), tuple(arc[-1]), arrowstyle="-|>",
            mutation_scale=10, color="#737B86", linewidth=1,
            shrinkA=0, shrinkB=0, zorder=3,
        )
    )
    axes[1].text(0, 0.68, "90°", ha="center", va="bottom", color="#454C55", fontsize=10)
    axes[1].set_title("Drehung um 90°", loc="left", pad=38, fontweight="semibold")
    axes[1].text(
        0, 1.08, "gegen den Uhrzeigersinn", transform=axes[1].transAxes,
        ha="left", va="bottom", color="#454C55", fontsize=10.5,
    )

    figure.text(
        0.5, 0.075, "Blau: Ausgangsvektor   ·   Orange: Ergebnis der Matrixmultiplikation",
        ha="center", va="center", fontsize=10.5, color="#454C55",
    )

    output_stem = Path(__file__).resolve().with_suffix("")
    svg_path = output_stem.with_suffix(".svg")
    figure.savefig(
        svg_path,
        metadata={
            "Title": "Matrix-mal-Vektor: Strecken, Stauchen und Drehen",
            "Description": (
                "Eigene mathematische Lehrbeispiele: u=(1, 1), "
                "S=diag(2, 0,5), Su=(2, 0,5); R ist eine 90-Grad-Drehung "
                "gegen den Uhrzeigersinn, Ru=(-1, 1). Gleiche Achsenmaßstäbe."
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

    print(f"Su = {scaled}; Ru = {rotated}; Drehung erhält die Länge.")
    for path in output_paths:
        print(f"{path} ({path.stat().st_size:,} Bytes)")


if __name__ == "__main__":
    main()
