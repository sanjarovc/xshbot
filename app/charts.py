"""Signal uchun EMA chiziqlari va Entry/SL/TP darajalari ko'rsatilgan
grafik (chart) yaratadi. Natija Telegram'ga rasm sifatida yuboriladi."""

import io

import matplotlib
matplotlib.use("Agg")  # GUI kerak emas, faqat fayl/bytes chiqarish uchun
import matplotlib.pyplot as plt

from app.signals import SignalResult, _ema

DARK_BG = "#0e1117"
GRID_COLOR = "#2a2e39"
PRICE_COLOR = "#e6e6e6"
EMA20_COLOR = "#2196f3"
EMA50_COLOR = "#ff9800"
BUY_COLOR = "#26a69a"
SELL_COLOR = "#ef5350"
SL_COLOR = "#ef5350"
TP_COLOR = "#26a69a"


def build_signal_chart(result: SignalResult, lookback: int = 60) -> io.BytesIO:
    """result.df ichidagi oxirgi `lookback` shamdan foydalanib PNG grafik
    yaratadi va BytesIO obyekti sifatida qaytaradi (Telegram'ga to'g'ridan
    to'g'ri yuborish uchun)."""
    df = result.df.tail(lookback).copy()
    df["ema20"] = _ema(df["close"], 20)
    df["ema50"] = _ema(df["close"], 50)

    fig, ax = plt.subplots(figsize=(9, 5), dpi=150)
    fig.patch.set_facecolor(DARK_BG)
    ax.set_facecolor(DARK_BG)

    x = range(len(df))
    ax.plot(x, df["close"], color=PRICE_COLOR, linewidth=1.4, label="Narx")
    ax.plot(x, df["ema20"], color=EMA20_COLOR, linewidth=1.1, label="EMA 20")
    ax.plot(x, df["ema50"], color=EMA50_COLOR, linewidth=1.1, label="EMA 50")

    # Entry/SL/TP gorizontal chiziqlari (faqat BUY/SELL signal bo'lsa)
    if result.signal_type in ("BUY", "SELL"):
        ax.axhline(result.entry, color="#ffffff", linewidth=1, linestyle="--", alpha=0.8)
        ax.text(len(df) - 1, result.entry, f" Entry {result.entry}", color="#ffffff",
                 fontsize=8, va="center", ha="left")

        ax.axhline(result.sl, color=SL_COLOR, linewidth=1, linestyle="--", alpha=0.8)
        ax.text(len(df) - 1, result.sl, f" SL {result.sl}", color=SL_COLOR,
                 fontsize=8, va="center", ha="left")

        ax.axhline(result.tp1, color=TP_COLOR, linewidth=1, linestyle="--", alpha=0.6)
        ax.text(len(df) - 1, result.tp1, f" TP1 {result.tp1}", color=TP_COLOR,
                 fontsize=8, va="center", ha="left")

        ax.axhline(result.tp2, color=TP_COLOR, linewidth=1, linestyle="--", alpha=0.9)
        ax.text(len(df) - 1, result.tp2, f" TP2 {result.tp2}", color=TP_COLOR,
                 fontsize=8, va="center", ha="left")

    title_color = BUY_COLOR if result.signal_type == "BUY" else (
        SELL_COLOR if result.signal_type == "SELL" else "#9e9e9e"
    )
    ax.set_title(f"{result.pair}  ·  {result.signal_type}", color=title_color,
                 fontsize=13, fontweight="bold", loc="left")

    ax.grid(color=GRID_COLOR, linewidth=0.5)
    ax.tick_params(colors="#9e9e9e", labelsize=8)
    ax.set_xticks([])
    for spine in ax.spines.values():
        spine.set_color(GRID_COLOR)

    legend = ax.legend(loc="upper left", facecolor=DARK_BG, edgecolor=GRID_COLOR,
                        labelcolor="#e6e6e6", fontsize=8)

    fig.tight_layout()

    buf = io.BytesIO()
    fig.savefig(buf, format="png", facecolor=fig.get_facecolor())
    plt.close(fig)
    buf.seek(0)
    return buf
