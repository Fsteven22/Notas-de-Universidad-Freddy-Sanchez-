# asset: algebra-u1-01-02-func
# tipo: funcion-matematica
# generador: matplotlib
# render: py -3.12 algebra-u1-01-02-func.py
# descripcion: Intersección de las rectas x + y = 4 y x - y = 2 en el punto (3, 1)

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
matplotlib.rcParams["svg.fonttype"] = "none"  # conserva texto real en el SVG

import matplotlib.pyplot as plt
import numpy as np


def main() -> None:
    x = np.linspace(-1, 5, 300)
    y1 = 4 - x  # x + y = 4
    y2 = x - 2  # x - y = 2

    fig, ax = plt.subplots(figsize=(6.4, 4.2), dpi=160)
    ax.plot(x, y1, color="#2c5aa0", linewidth=2.2, label=r"$y = 4 - x$")
    ax.plot(x, y2, color="#1e8449", linewidth=2.2, label=r"$y = x - 2$")
    ax.scatter([3], [1], color="#c0392b", s=55, zorder=5)
    ax.annotate(
        r"Solución $(3, 1)$",
        xy=(3, 1),
        xytext=(3.35, 2.1),
        fontsize=10,
        color="#c0392b",
        arrowprops={"arrowstyle": "->", "color": "#c0392b", "lw": 1.2},
    )
    ax.axhline(0, color="#555555", linewidth=0.8)
    ax.axvline(0, color="#555555", linewidth=0.8)
    ax.set_xlim(-1, 5)
    ax.set_ylim(-3, 6)
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_xticks([-1, 0, 1, 2, 3, 4, 5])
    ax.set_yticks([-3, -2, -1, 0, 1, 2, 3, 4, 5, 6])
    ax.grid(True, linestyle=":", alpha=0.45)
    ax.legend(loc="upper right", framealpha=0.95)
    ax.set_title("Interpretación geométrica de un S.E.L. 2×2")

    fig.tight_layout()
    fig.savefig(Path(__file__).with_suffix(".svg"), format="svg", transparent=False, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    main()
