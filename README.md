# Trading Signal Telegram Bot

XAUUSD, BTCUSD, EURUSD juftliklari bo'yicha texnik tahlilga asoslangan
(EMA20/EMA50 trend + RSI14 + ATR14) savdo signallarini beruvchi Telegram bot.

## ⚠️ Muhim ogohlantirish

Bu bot **moliyaviy maslahat bermaydi**. Signallar oddiy texnik indikatorlar
asosida avtomatik hisoblanadi va kafolatlangan foyda bermaydi. Savdo yuqori
risk bilan bog'liq — botni ishlatishdan oldin strategiyani tarixiy
ma'lumotlarda sinab ko'ring (backtest) va faqat yo'qotishga tayyor bo'lgan
mablag' bilan savdo qiling.

## Tuzilma

```
trading_bot/
├── main.py              # Bot kirish nuqtasi
├── requirements.txt
├── .env.example
├── data/                # Foydalanuvchi sozlamalari (avtomatik yaratiladi)
└── app/
    ├── locales.py       # UZ/RU/EN tarjimalar
    ├── storage.py       # Foydalanuvchi sozlamalarini saqlash (JSON)
    ├── signals.py        # Narx olish + EMA/RSI/ATR hisoblash
    ├── keyboards.py      # Inline tugmalar
    └── handlers.py       # Bot logikasi (/start, tugmalar)
```

## O'rnatish

1. **Bot yaratish**: Telegram'da [@BotFather](https://t.me/BotFather) ga
   yozing → `/newbot` → nom va username bering → sizga **BOT_TOKEN** beriladi.

2. **Narx API kaliti**: [twelvedata.com](https://twelvedata.com/) da bepul
   ro'yxatdan o'ting (karta shart emas) → Dashboard'dan **API key** ni
   nusxalang. Bepul tarif: ~800 so'rov/kun, 8 so'rov/daqiqa — bu bot uchun
   yetarli (bot narxlarni 60 soniyaga keshlaydi).

3. **Loyihani sozlash**:
   ```bash
   cd trading_bot
   python3 -m venv venv
   source venv/bin/activate       # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   cp .env.example .env
   ```
   `.env` faylini oching va `BOT_TOKEN` hamda `TWELVE_DATA_API_KEY`
   qiymatlarini kiriting.

4. **Ishga tushirish**:
   ```bash
   python main.py
   ```
   Telegram'da botingizni toping va `/start` bosing.

## Doimiy ishlashi uchun (server/VPS)

Bot serverda uzluksiz ishlashi uchun `systemd`, `pm2`, yoki `screen`/`tmux`
dan foydalaning. Masalan systemd bilan:

```ini
# /etc/systemd/system/tradingbot.service
[Unit]
Description=Trading Signal Telegram Bot
After=network.target

[Service]
WorkingDirectory=/path/to/trading_bot
ExecStart=/path/to/trading_bot/venv/bin/python main.py
Restart=always
EnvironmentFile=/path/to/trading_bot/.env

[Install]
WantedBy=multi-user.target
```

## Bo'limlar

- **📈 Signal olish** — XAUUSD / BTCUSD / EURUSD tanlab, grafik (EMA20/EMA50,
  Entry/SL/TP chiziqlari) bilan birga signal olish
- **🔬 Signal kuchi** — 15min va 1soatlik trendlarni solishtirib, RSI va
  trend kuchini hisobga olib "Kuchli / O'rta / Zaif" deb baholaydi
- **🧮 Lot hisoblash** — depozit va risk darajasi (sozlamalarda tanlangan
  1%/2%/3%) asosida tavsiya etilgan pozitsiya hajmini hisoblaydi
- **🔔 Narx ogohlantirish** — istalgan juftlik uchun maqsad narx qo'yiladi,
  bot har 2 daqiqada tekshirib, narx yetganda avtomatik xabar yuboradi
- **📊 Bozor holati** — barcha juftliklarning joriy narxi va trendi
- **⭐ Sevimli juftliklar** — tez-tez kuzatiladigan juftliklarni belgilash
- **⚙️ Sozlamalar** — til (UZ/RU/EN) va risk darajasi (past/o'rta/yuqori)
- **❓ Yordam** / **ℹ️ Bot haqida**

## ⚠️ API kaliti haqida eslatma

`.env.example` faylida Twelve Data API kaliti allaqachon to'ldirilgan. Bu
sizning shaxsiy kalitingiz — uni GitHub kabi ochiq joyga yuklamang. Agar
loyihani versiyalash tizimiga (git) qo'shsangiz, albatta `.env` faylini
(nusxa emas, asl faylni) `.gitignore` orqali chetlab o'ting — bu allaqachon
sozlangan.

## Keyingi qadamlar (kengaytirish g'oyalari)

- **Statistika**: berilgan signallarning tarixiy natijasini kuzatish va
  win-rate ko'rsatish (buning uchun signallarni bazaga yozib borish kerak).
- **Ko'proq juftliklar**: `app/signals.py` dagi `PAIR_DISPLAY` lug'atiga
  yangi juftlik qo'shish yetarli (Twelve Data qo'llab-quvvatlasa).
- **Backtest**: strategiyani joriy ishlatishdan oldin tarixiy ma'lumotda
  sinab, win-rate va risk/reward statistikasini hisoblash tavsiya etiladi.
- **To'lovli obuna / admin panel**: agar botni tijorat sifatida ishlatmoqchi
  bo'lsangiz, Telegram Stars yoki tashqi to'lov tizimi orqali premium
  signallarni cheklash mumkin.
