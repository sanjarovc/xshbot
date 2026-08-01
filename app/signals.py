"""
Narx ma'lumotini Twelve Data API orqali oladi va texnik indikatorlar
(EMA20, EMA50, RSI14, ATR14) asosida savdo signalini hisoblaydi.

MUHIM: Bu yerdagi mantiq ODDIY trend-following strategiya bo'lib,
kafolatlangan foyda bermaydi. Signal sifati ulanadigan ma'lumot manbai
va tanlangan strategiyaga bog'liq. Ishlab chiqarishga chiqarishdan oldin
tarixiy ma'lumotlarda sinab ko'rish (backtest) tavsiya etiladi.
"""

import os
import time
from dataclasses import dataclass

import numpy as np
import pandas as pd
import requests

TWELVE_DATA_API_KEY = os.environ.get("TWELVE_DATA_API_KEY", "")
TWELVE_DATA_BASE_URL = "https://api.twelvedata.com/time_series"

# Twelve Data'dagi belgilanish shu juftliklar uchun to'g'ridan-to'g'ri mos keladi
SUPPORTED_PAIRS = ["XAU/USD", "BTC/USD", "EUR/USD"]
PAIR_DISPLAY = {
    "XAU/USD": "XAUUSD",
    "BTC/USD": "BTCUSD",
    "EUR/USD": "EURUSD",
}

# Risk darajasiga qarab ATR multiplikatorlari (SL va TP masofasi)
RISK_MULTIPLIERS = {
    "low": {"sl": 1.0, "tp1": 1.0, "tp2": 1.8},
    "medium": {"sl": 1.5, "tp1": 1.5, "tp2": 3.0},
    "high": {"sl": 2.2, "tp1": 2.2, "tp2": 4.5},
}

_CACHE = {}
_CACHE_TTL_SECONDS = 60


@dataclass
class SignalResult:
    pair: str
    signal_type: str  # "BUY" | "SELL" | "NEUTRAL"
    trend: str  # "up" | "down" | "flat"
    entry: float
    sl: float | None
    tp1: float | None
    tp2: float | None
    rr: float | None
    rsi: float
    timestamp: str
    confidence: str = "medium"  # "strong" | "medium" | "weak"
    atr: float = 0.0
    df: object = None  # chart chizish uchun ichki DataFrame (JSON'ga kiritilmaydi)


class SignalError(Exception):
    pass


def _fetch_candles(symbol: str, interval: str = "15min", outputsize: int = 100) -> pd.DataFrame:
    """Twelve Data'dan OHLC sham (candle) ma'lumotlarini oladi.
    Natijalarni 60 soniyaga keshlaydi, shunda API limitiga tez tegib
    ketilmaydi."""
    cache_key = f"{symbol}:{interval}"
    cached = _CACHE.get(cache_key)
    if cached and (time.time() - cached["ts"] < _CACHE_TTL_SECONDS):
        return cached["df"]

    if not TWELVE_DATA_API_KEY:
        raise SignalError("TWELVE_DATA_API_KEY sozlanmagan")

    params = {
        "symbol": symbol,
        "interval": interval,
        "outputsize": outputsize,
        "apikey": TWELVE_DATA_API_KEY,
        "order": "ASC",
    }
    resp = requests.get(TWELVE_DATA_BASE_URL, params=params, timeout=15)
    data = resp.json()

    if "values" not in data:
        # Twelve Data xato bo'lsa {"status": "error", "message": "..."} qaytaradi
        raise SignalError(data.get("message", "Noma'lum API xatosi"))

    df = pd.DataFrame(data["values"])
    df = df.rename(columns={
        "datetime": "time",
        "open": "open",
        "high": "high",
        "low": "low",
        "close": "close",
    })
    for col in ["open", "high", "low", "close"]:
        df[col] = df[col].astype(float)
    df["time"] = pd.to_datetime(df["time"])
    df = df.sort_values("time").reset_index(drop=True)

    _CACHE[cache_key] = {"df": df, "ts": time.time()}
    return df


def _ema(series: pd.Series, period: int) -> pd.Series:
    return series.ewm(span=period, adjust=False).mean()


def _rsi(series: pd.Series, period: int = 14) -> pd.Series:
    delta = series.diff()
    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)
    avg_gain = gain.rolling(window=period).mean()
    avg_loss = loss.rolling(window=period).mean()
    rs = avg_gain / avg_loss.replace(0, np.nan)
    rsi = 100 - (100 / (1 + rs))
    return rsi.fillna(50)


def _atr(df: pd.DataFrame, period: int = 14) -> pd.Series:
    high, low, close = df["high"], df["low"], df["close"]
    prev_close = close.shift(1)
    tr = pd.concat([
        high - low,
        (high - prev_close).abs(),
        (low - prev_close).abs(),
    ], axis=1).max(axis=1)
    return tr.rolling(window=period).mean()


def _higher_timeframe_trend(symbol: str) -> str | None:
    """1 soatlik grafikda trendni aniqlaydi — kichik (15min) signalni
    tasdiqlash uchun qo'shimcha filtr sifatida ishlatiladi. Xato bo'lsa
    None qaytaradi (signal berishni to'xtatmaydi, faqat confidence pastroq
    bo'ladi)."""
    try:
        df_h = _fetch_candles(symbol, interval="1h", outputsize=60)
    except SignalError:
        return None
    if len(df_h) < 55:
        return None
    ema20 = _ema(df_h["close"], 20).iloc[-1]
    ema50 = _ema(df_h["close"], 50).iloc[-1]
    if ema20 > ema50:
        return "up"
    if ema20 < ema50:
        return "down"
    return "flat"


def _compute_confidence(signal_type: str, trend_15m: str, trend_1h: str | None,
                         rsi: float, ema20: float, ema50: float, atr: float) -> str:
    """Bir necha omilni birlashtirib signalning ishonchlilik darajasini
    baholaydi. Bu KAFOLAT emas — faqat qo'shimcha filtr sifatida
    foydalanuvchiga ko'rsatiladi."""
    if signal_type == "NEUTRAL":
        return "weak"

    score = 0

    # 1) Katta taymfreym (1soat) trendi bilan mos kelishi
    if trend_1h is not None:
        if trend_1h == trend_15m:
            score += 2
        elif trend_1h == "flat":
            score += 1
    else:
        score += 1  # ma'lumot yo'q bo'lsa neytral ball

    # 2) RSI ideal zonada joylashganmi (kuchli, lekin haddan tashqari emas)
    if signal_type == "BUY" and 45 <= rsi <= 65:
        score += 1
    elif signal_type == "SELL" and 35 <= rsi <= 55:
        score += 1

    # 3) EMA20/EMA50 orasidagi masofa ATR'ga nisbatan (trend kuchi)
    if atr > 0 and abs(ema20 - ema50) / atr >= 0.3:
        score += 1

    if score >= 4:
        return "strong"
    if score >= 2:
        return "medium"
    return "weak"


def get_signal(display_pair: str, risk: str = "medium") -> SignalResult:
    """display_pair: 'XAUUSD' | 'BTCUSD' | 'EURUSD'."""
    symbol_map = {v: k for k, v in PAIR_DISPLAY.items()}
    symbol = symbol_map.get(display_pair)
    if symbol is None:
        raise SignalError(f"Noma'lum juftlik: {display_pair}")

    df = _fetch_candles(symbol)
    if len(df) < 55:
        raise SignalError("Yetarli tarixiy ma'lumot yo'q")

    df["ema20"] = _ema(df["close"], 20)
    df["ema50"] = _ema(df["close"], 50)
    df["rsi14"] = _rsi(df["close"], 14)
    df["atr14"] = _atr(df, 14)

    last = df.iloc[-1]
    price = last["close"]
    ema20, ema50 = last["ema20"], last["ema50"]
    rsi = last["rsi14"]
    atr = last["atr14"]

    if pd.isna(atr) or atr == 0:
        raise SignalError("ATR hisoblab bo'lmadi")

    # Trend aniqlash
    if ema20 > ema50:
        trend = "up"
    elif ema20 < ema50:
        trend = "down"
    else:
        trend = "flat"

    mult = RISK_MULTIPLIERS.get(risk, RISK_MULTIPLIERS["medium"])

    signal_type = "NEUTRAL"
    sl = tp1 = tp2 = rr = None

    # Oddiy trend-following mantiq: trend + RSI moment tasdiqlasa signal beriladi
    if trend == "up" and 40 <= rsi <= 70:
        signal_type = "BUY"
        sl = price - mult["sl"] * atr
        tp1 = price + mult["tp1"] * atr
        tp2 = price + mult["tp2"] * atr
        rr = round((tp1 - price) / (price - sl), 2) if price != sl else None
    elif trend == "down" and 30 <= rsi <= 60:
        signal_type = "SELL"
        sl = price + mult["sl"] * atr
        tp1 = price - mult["tp1"] * atr
        tp2 = price - mult["tp2"] * atr
        rr = round((price - tp1) / (sl - price), 2) if price != sl else None

    def _round(v):
        if v is None:
            return None
        # XAU/BTC ko'proq, EUR kamroq kasr xonasi bilan chiroyliroq ko'rinadi
        decimals = 2 if display_pair in ("XAUUSD", "BTCUSD") else 5
        return round(v, decimals)

    trend_1h = _higher_timeframe_trend(symbol)
    confidence = _compute_confidence(signal_type, trend, trend_1h, rsi, ema20, ema50, atr)

    return SignalResult(
        pair=display_pair,
        signal_type=signal_type,
        trend=trend,
        entry=_round(price),
        sl=_round(sl),
        tp1=_round(tp1),
        tp2=_round(tp2),
        rr=rr,
        rsi=round(rsi, 1),
        timestamp=last["time"].strftime("%Y-%m-%d %H:%M UTC"),
        confidence=confidence,
        atr=float(atr),
        df=df,
    )


def get_current_price(display_pair: str) -> float | None:
    """Ogohlantirishlarni tekshirish uchun engil funksiya — to'liq signal
    hisoblamasdan faqat oxirgi narxni qaytaradi (keshdan foydalanadi)."""
    symbol_map = {v: k for k, v in PAIR_DISPLAY.items()}
    symbol = symbol_map.get(display_pair)
    if symbol is None:
        return None
    try:
        df = _fetch_candles(symbol)
    except SignalError:
        return None
    if df.empty:
        return None
    return float(df.iloc[-1]["close"])


def get_market_overview() -> list[SignalResult]:
    """Barcha qo'llab-quvvatlanadigan juftliklar uchun qisqa holatni qaytaradi."""
    results = []
    for display_pair in PAIR_DISPLAY.values():
        try:
            results.append(get_signal(display_pair))
        except SignalError:
            continue
    return results
