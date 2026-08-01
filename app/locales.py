"""Barcha matnlar shu yerda saqlanadi. Yangi til qo'shish uchun
LOCALES lug'atiga yangi kalit (masalan 'tr') qo'shing va barcha
kalitlar uchun tarjima yozing."""

LOCALES = {
    "uz": {
        "choose_language": "🌐 Tilni tanlang:",
        "language_set": "✅ Til o'zbekcha qilib o'rnatildi.",
        "welcome": (
            "👋 Assalomu alaykum, {name}!\n\n"
            "Bu bot sizga *XAUUSD, BTCUSD, EURUSD* juftliklari bo'yicha "
            "texnik tahlilga asoslangan savdo signallarini taqdim etadi.\n\n"
            "Quyidagi bo'limlardan birini tanlang 👇"
        ),
        "menu_signal": "📈 Signal olish",
        "menu_settings": "⚙️ Sozlamalar",
        "menu_market": "📊 Bozor holati",
        "menu_stats": "📉 Statistika",
        "menu_favorites": "⭐ Sevimli juftliklar",
        "menu_alerts": "🔔 Narx haqida ogohlantirish",
        "menu_help": "❓ Yordam",
        "menu_about": "ℹ️ Bot haqida",
        "back": "⬅️ Orqaga",
        "main_menu_title": "🏠 Asosiy menyu",
        "choose_pair": "💱 Signal olish uchun juftlikni tanlang:",
        "fetching_signal": "⏳ {pair} uchun bozor tahlil qilinmoqda...",
        "settings_title": "⚙️ *Sozlamalar*",
        "settings_language": "🌐 Tilni o'zgartirish",
        "settings_risk": "🎯 Risk darajasi: {risk}",
        "settings_notify_on": "🔔 Bildirishnomalar: Yoqilgan",
        "settings_notify_off": "🔕 Bildirishnomalar: O'chirilgan",
        "risk_low": "Past",
        "risk_medium": "O'rta",
        "risk_high": "Yuqori",
        "choose_risk": "🎯 O'zingizga mos risk darajasini tanlang:\n\n"
                       "Past — tor SL/TP (xavfsizroq, kichik foyda)\n"
                       "O'rta — standart SL/TP\n"
                       "Yuqori — keng SL/TP (ko'proq potensial foyda, ko'proq risk)",
        "risk_saved": "✅ Risk darajasi saqlandi: {risk}",
        "market_title": "📊 *Bozor holati* — asosiy juftliklar bo'yicha joriy narx va trend:",
        "help_text": (
            "❓ *Yordam*\n\n"
            "1️⃣ *Signal olish* — juftlikni tanlang, bot EMA, RSI va ATR "
            "indikatorlari asosida signal beradi (Entry, SL, TP1, TP2).\n"
            "2️⃣ *Sozlamalar* — tilni va risk darajangizni sozlang.\n"
            "3️⃣ *Bozor holati* — barcha juftliklarning joriy narxi va trendi.\n"
            "4️⃣ *Sevimlilar* — tez-tez kuzatadigan juftliklaringizni saqlang.\n\n"
            "⚠️ Botdan foydalanishda savollar bo'lsa, /help buyrug'ini yuboring."
        ),
        "about_text": (
            "ℹ️ *Bot haqida*\n\n"
            "Ushbu bot texnik tahlil (EMA, RSI, ATR) asosida avtomatik "
            "signal generatsiya qiladi. Bot moliyaviy maslahatchi emas.\n\n"
            "*Muhim ogohlantirish:* Barcha signallar faqat ma'lumot uchun. "
            "Savdo yuqori risk bilan bog'liq, o'z kapitalingizni boshqaring "
            "va faqat yo'qotishga tayyor bo'lgan mablag' bilan savdo qiling."
        ),
        "disclaimer": (
            "\n\n⚠️ _Bu moliyaviy maslahat emas. Signal texnik indikatorlar "
            "asosida avtomatik hisoblangan. O'z risk boshqaruvingizni qo'llang._"
        ),
        "signal_buy": "🟢 BUY (SOTIB OLISH)",
        "signal_sell": "🔴 SELL (SOTISH)",
        "signal_neutral": "⚪️ NEUTRAL (Hozircha kutish tavsiya etiladi)",
        "signal_card": (
            "📊 *{pair}* — {signal_type}\n"
            "{trend_emoji} Trend: {trend}\n"
            "📶 RSI(14): {rsi}\n"
            "🔬 Signal kuchi: {confidence}\n\n"
            "🎯 *Entry:* `{entry}`\n"
            "🛑 *Stop Loss:* `{sl}`\n"
            "✅ *Take Profit 1:* `{tp1}`\n"
            "✅ *Take Profit 2:* `{tp2}`\n"
            "⚖️ *Risk/Reward:* 1:{rr}\n\n"
            "🕒 Vaqt: {time}"
        ),
        "signal_neutral_card": (
            "📊 *{pair}*\n"
            "{trend_emoji} Trend: {trend}\n"
            "📶 RSI(14): {rsi}\n\n"
            "⚪️ Hozirda aniq signal yo'q — bozor tebranishsiz "
            "(konsolidatsiya) holatida. Kutish tavsiya etiladi."
        ),
        "error_fetch": (
            "⚠️ Narx ma'lumotini olib bo'lmadi. API kalit sozlanmagan bo'lishi "
            "yoki so'rov limiti tugagan bo'lishi mumkin. Birozdan so'ng qayta "
            "urinib ko'ring."
        ),
        "trend_up": "O'sish (Bullish)",
        "trend_down": "Pasayish (Bearish)",
        "trend_flat": "Yon tomon (Flat)",
        "added_favorite": "⭐ {pair} sevimlilarga qo'shildi.",
        "removed_favorite": "❌ {pair} sevimlilardan o'chirildi.",
        "favorites_empty": "Sizda hali sevimli juftliklar yo'q.",
        "favorites_title": "⭐ *Sevimli juftliklaringiz:*",
        "alerts_intro": "🔔 *Narx ogohlantirish* — narx belgilagan darajaga yetganda bot sizga xabar beradi.",
        "menu_add_alert": "➕ Yangi ogohlantirish",
        "menu_my_alerts": "📋 Mening ogohlantirishlarim",
        "alert_choose_pair": "💱 Qaysi juftlik uchun ogohlantirish qo'yasiz?",
        "alert_ask_price": "✍️ {pair} uchun narxni kiriting (masalan: 2050.5).\nJoriy narx: `{current}`",
        "alert_invalid_number": "⚠️ Noto'g'ri format. Iltimos, faqat son kiriting (masalan: 2050.5).",
        "alert_set_success": "🔔 *{pair}* narxi *{target}* ga yetganda (hozirgi: {current}) sizga xabar beriladi.",
        "alert_list_title": "🔔 *Sizning faol ogohlantirishlaringiz:*",
        "alert_list_empty": "Sizda hozircha faol ogohlantirish yo'q.",
        "alert_removed": "❌ Ogohlantirish bekor qilindi.",
        "alert_triggered": "🔔 *{pair}* narxi *{target}* darajasiga yetdi!\nJoriy narx: `{price}`",
        "alert_item": "{emoji} {pair} — `{target}` ({direction})",
        "direction_above": "yuqoriga yetganda",
        "direction_below": "pastga tushganda",
        "confidence_strong": "🟢 Kuchli",
        "confidence_medium": "🟡 O'rta",
        "confidence_weak": "🔴 Zaif",
        "confidence_label": "Signal kuchi",
        "menu_lotcalc": "🧮 Lot hisoblash",
        "lotcalc_ask_balance": "💰 Depozit hajmingizni kiriting (USD), masalan: 500",
        "lotcalc_invalid": "⚠️ Noto'g'ri format. Iltimos, faqat son kiriting (masalan: 500).",
        "lotcalc_result": (
            "🧮 *Pozitsiya hajmi hisob-kitobi* — {pair}\n\n"
            "💰 Depozit: `{balance}` USD\n"
            "🎯 Risk darajasi: {risk_pct}% (`{risk_amount}` USD)\n"
            "📏 Entry–SL masofasi: `{distance}`\n\n"
            "📦 *Tavsiya etilgan hajm:* `{units}` birlik\n\n"
            "_Bu soddalashtirilgan hisob-kitob. Broker lot/kontrakt hajmi "
            "qoidalari farq qilishi mumkin — savdo qilishdan oldin broker "
            "spetsifikatsiyasini tekshiring._"
        ),
        "no_active_signal": "⚠️ Avval \"Signal olish\" orqali signal oling, keyin lot hisoblang.",
    },
    "ru": {
        "choose_language": "🌐 Выберите язык:",
        "language_set": "✅ Язык установлен на русский.",
        "welcome": (
            "👋 Здравствуйте, {name}!\n\n"
            "Этот бот предоставляет торговые сигналы на основе технического "
            "анализа по парам *XAUUSD, BTCUSD, EURUSD*.\n\n"
            "Выберите раздел ниже 👇"
        ),
        "menu_signal": "📈 Получить сигнал",
        "menu_settings": "⚙️ Настройки",
        "menu_market": "📊 Состояние рынка",
        "menu_stats": "📉 Статистика",
        "menu_favorites": "⭐ Избранные пары",
        "menu_alerts": "🔔 Ценовые оповещения",
        "menu_help": "❓ Помощь",
        "menu_about": "ℹ️ О боте",
        "back": "⬅️ Назад",
        "main_menu_title": "🏠 Главное меню",
        "choose_pair": "💱 Выберите пару для получения сигнала:",
        "fetching_signal": "⏳ Анализируем рынок по {pair}...",
        "settings_title": "⚙️ *Настройки*",
        "settings_language": "🌐 Изменить язык",
        "settings_risk": "🎯 Уровень риска: {risk}",
        "settings_notify_on": "🔔 Уведомления: Включены",
        "settings_notify_off": "🔕 Уведомления: Выключены",
        "risk_low": "Низкий",
        "risk_medium": "Средний",
        "risk_high": "Высокий",
        "choose_risk": "🎯 Выберите подходящий уровень риска:\n\n"
                       "Низкий — узкий SL/TP (безопаснее, меньше прибыль)\n"
                       "Средний — стандартный SL/TP\n"
                       "Высокий — широкий SL/TP (больше потенциал, больше риск)",
        "risk_saved": "✅ Уровень риска сохранён: {risk}",
        "market_title": "📊 *Состояние рынка* — текущие цены и тренды по основным парам:",
        "help_text": (
            "❓ *Помощь*\n\n"
            "1️⃣ *Получить сигнал* — выберите пару, бот выдаст сигнал на основе "
            "индикаторов EMA, RSI и ATR (Entry, SL, TP1, TP2).\n"
            "2️⃣ *Настройки* — язык и уровень риска.\n"
            "3️⃣ *Состояние рынка* — текущие цены и тренды по всем парам.\n"
            "4️⃣ *Избранное* — сохраняйте пары, за которыми следите.\n\n"
            "⚠️ Если есть вопросы — отправьте /help."
        ),
        "about_text": (
            "ℹ️ *О боте*\n\n"
            "Бот автоматически генерирует сигналы на основе технического "
            "анализа (EMA, RSI, ATR). Бот не является финансовым советником.\n\n"
            "*Важное предупреждение:* Все сигналы предоставлены только в "
            "информационных целях. Торговля сопряжена с высоким риском — "
            "управляйте капиталом ответственно и торгуйте только теми "
            "средствами, потерю которых вы готовы принять."
        ),
        "disclaimer": (
            "\n\n⚠️ _Это не финансовый совет. Сигнал рассчитан автоматически "
            "на основе индикаторов. Управляйте риском самостоятельно._"
        ),
        "signal_buy": "🟢 BUY (ПОКУПКА)",
        "signal_sell": "🔴 SELL (ПРОДАЖА)",
        "signal_neutral": "⚪️ NEUTRAL (Рекомендуется подождать)",
        "signal_card": (
            "📊 *{pair}* — {signal_type}\n"
            "{trend_emoji} Тренд: {trend}\n"
            "📶 RSI(14): {rsi}\n"
            "🔬 Сила сигнала: {confidence}\n\n"
            "🎯 *Вход:* `{entry}`\n"
            "🛑 *Stop Loss:* `{sl}`\n"
            "✅ *Take Profit 1:* `{tp1}`\n"
            "✅ *Take Profit 2:* `{tp2}`\n"
            "⚖️ *Risk/Reward:* 1:{rr}\n\n"
            "🕒 Время: {time}"
        ),
        "signal_neutral_card": (
            "📊 *{pair}*\n"
            "{trend_emoji} Тренд: {trend}\n"
            "📶 RSI(14): {rsi}\n\n"
            "⚪️ Сейчас чёткого сигнала нет — рынок в состоянии консолидации. "
            "Рекомендуется подождать."
        ),
        "error_fetch": (
            "⚠️ Не удалось получить данные о цене. Возможно, API-ключ не "
            "настроен или лимит запросов исчерпан. Попробуйте позже."
        ),
        "trend_up": "Рост (Bullish)",
        "trend_down": "Падение (Bearish)",
        "trend_flat": "Боковой тренд (Flat)",
        "added_favorite": "⭐ {pair} добавлена в избранное.",
        "removed_favorite": "❌ {pair} удалена из избранного.",
        "favorites_empty": "У вас пока нет избранных пар.",
        "favorites_title": "⭐ *Ваши избранные пары:*",
        "alerts_intro": "🔔 *Ценовые оповещения* — бот уведомит вас, когда цена достигнет заданного уровня.",
        "menu_add_alert": "➕ Новое оповещение",
        "menu_my_alerts": "📋 Мои оповещения",
        "alert_choose_pair": "💱 Для какой пары установить оповещение?",
        "alert_ask_price": "✍️ Введите цену для {pair} (например: 2050.5).\nТекущая цена: `{current}`",
        "alert_invalid_number": "⚠️ Неверный формат. Введите число (например: 2050.5).",
        "alert_set_success": "🔔 Вы получите уведомление, когда *{pair}* достигнет *{target}* (сейчас: {current}).",
        "alert_list_title": "🔔 *Ваши активные оповещения:*",
        "alert_list_empty": "У вас пока нет активных оповещений.",
        "alert_removed": "❌ Оповещение удалено.",
        "alert_triggered": "🔔 *{pair}* достиг уровня *{target}*!\nТекущая цена: `{price}`",
        "alert_item": "{emoji} {pair} — `{target}` ({direction})",
        "direction_above": "при росте выше",
        "direction_below": "при падении ниже",
        "confidence_strong": "🟢 Сильный",
        "confidence_medium": "🟡 Средний",
        "confidence_weak": "🔴 Слабый",
        "confidence_label": "Сила сигнала",
        "menu_lotcalc": "🧮 Рассчитать объём",
        "lotcalc_ask_balance": "💰 Введите размер депозита (USD), например: 500",
        "lotcalc_invalid": "⚠️ Неверный формат. Введите число (например: 500).",
        "lotcalc_result": (
            "🧮 *Расчёт размера позиции* — {pair}\n\n"
            "💰 Депозит: `{balance}` USD\n"
            "🎯 Уровень риска: {risk_pct}% (`{risk_amount}` USD)\n"
            "📏 Расстояние Entry–SL: `{distance}`\n\n"
            "📦 *Рекомендуемый объём:* `{units}` единиц\n\n"
            "_Это упрощённый расчёт. Правила лота/контракта у брокера могут "
            "отличаться — проверьте спецификацию перед сделкой._"
        ),
        "no_active_signal": "⚠️ Сначала получите сигнал в разделе «Получить сигнал».",
    },
    "en": {
        "choose_language": "🌐 Choose your language:",
        "language_set": "✅ Language set to English.",
        "welcome": (
            "👋 Hello, {name}!\n\n"
            "This bot provides trading signals based on technical analysis "
            "for *XAUUSD, BTCUSD, EURUSD*.\n\n"
            "Choose a section below 👇"
        ),
        "menu_signal": "📈 Get Signal",
        "menu_settings": "⚙️ Settings",
        "menu_market": "📊 Market Overview",
        "menu_stats": "📉 Statistics",
        "menu_favorites": "⭐ Favorite Pairs",
        "menu_alerts": "🔔 Price Alerts",
        "menu_help": "❓ Help",
        "menu_about": "ℹ️ About Bot",
        "back": "⬅️ Back",
        "main_menu_title": "🏠 Main Menu",
        "choose_pair": "💱 Choose a pair to get a signal:",
        "fetching_signal": "⏳ Analyzing the market for {pair}...",
        "settings_title": "⚙️ *Settings*",
        "settings_language": "🌐 Change Language",
        "settings_risk": "🎯 Risk level: {risk}",
        "settings_notify_on": "🔔 Notifications: On",
        "settings_notify_off": "🔕 Notifications: Off",
        "risk_low": "Low",
        "risk_medium": "Medium",
        "risk_high": "High",
        "choose_risk": "🎯 Choose the risk level that fits you:\n\n"
                       "Low — tight SL/TP (safer, smaller profit)\n"
                       "Medium — standard SL/TP\n"
                       "High — wide SL/TP (more potential profit, more risk)",
        "risk_saved": "✅ Risk level saved: {risk}",
        "market_title": "📊 *Market Overview* — current price and trend for main pairs:",
        "help_text": (
            "❓ *Help*\n\n"
            "1️⃣ *Get Signal* — pick a pair, the bot analyzes EMA, RSI and ATR "
            "indicators and returns Entry, SL, TP1, TP2.\n"
            "2️⃣ *Settings* — adjust language and risk level.\n"
            "3️⃣ *Market Overview* — current price and trend for all pairs.\n"
            "4️⃣ *Favorites* — save the pairs you track most.\n\n"
            "⚠️ If you have questions, send /help."
        ),
        "about_text": (
            "ℹ️ *About this bot*\n\n"
            "This bot automatically generates signals based on technical "
            "analysis (EMA, RSI, ATR). It is not a licensed financial advisor.\n\n"
            "*Important disclaimer:* All signals are for informational "
            "purposes only. Trading carries high risk — manage your capital "
            "responsibly and only trade money you can afford to lose."
        ),
        "disclaimer": (
            "\n\n⚠️ _This is not financial advice. The signal is auto-generated "
            "from technical indicators. Manage your own risk._"
        ),
        "signal_buy": "🟢 BUY",
        "signal_sell": "🔴 SELL",
        "signal_neutral": "⚪️ NEUTRAL (Waiting is recommended)",
        "signal_card": (
            "📊 *{pair}* — {signal_type}\n"
            "{trend_emoji} Trend: {trend}\n"
            "📶 RSI(14): {rsi}\n"
            "🔬 Signal strength: {confidence}\n\n"
            "🎯 *Entry:* `{entry}`\n"
            "🛑 *Stop Loss:* `{sl}`\n"
            "✅ *Take Profit 1:* `{tp1}`\n"
            "✅ *Take Profit 2:* `{tp2}`\n"
            "⚖️ *Risk/Reward:* 1:{rr}\n\n"
            "🕒 Time: {time}"
        ),
        "signal_neutral_card": (
            "📊 *{pair}*\n"
            "{trend_emoji} Trend: {trend}\n"
            "📶 RSI(14): {rsi}\n\n"
            "⚪️ No clear signal right now — the market looks like it's "
            "consolidating. Waiting is recommended."
        ),
        "error_fetch": (
            "⚠️ Couldn't fetch price data. The API key may not be configured "
            "or the request limit may be exhausted. Please try again shortly."
        ),
        "trend_up": "Uptrend (Bullish)",
        "trend_down": "Downtrend (Bearish)",
        "trend_flat": "Sideways (Flat)",
        "added_favorite": "⭐ {pair} added to favorites.",
        "removed_favorite": "❌ {pair} removed from favorites.",
        "favorites_empty": "You don't have any favorite pairs yet.",
        "favorites_title": "⭐ *Your favorite pairs:*",
        "alerts_intro": "🔔 *Price Alerts* — the bot will notify you when price reaches your target level.",
        "menu_add_alert": "➕ New Alert",
        "menu_my_alerts": "📋 My Alerts",
        "alert_choose_pair": "💱 Which pair do you want to set an alert for?",
        "alert_ask_price": "✍️ Enter the target price for {pair} (e.g. 2050.5).\nCurrent price: `{current}`",
        "alert_invalid_number": "⚠️ Invalid format. Please enter a number (e.g. 2050.5).",
        "alert_set_success": "🔔 You'll be notified when *{pair}* reaches *{target}* (current: {current}).",
        "alert_list_title": "🔔 *Your active alerts:*",
        "alert_list_empty": "You don't have any active alerts yet.",
        "alert_removed": "❌ Alert removed.",
        "alert_triggered": "🔔 *{pair}* reached *{target}*!\nCurrent price: `{price}`",
        "alert_item": "{emoji} {pair} — `{target}` ({direction})",
        "direction_above": "when it rises above",
        "direction_below": "when it drops below",
        "confidence_strong": "🟢 Strong",
        "confidence_medium": "🟡 Medium",
        "confidence_weak": "🔴 Weak",
        "confidence_label": "Signal strength",
        "menu_lotcalc": "🧮 Position Size Calculator",
        "lotcalc_ask_balance": "💰 Enter your account balance (USD), e.g. 500",
        "lotcalc_invalid": "⚠️ Invalid format. Please enter a number (e.g. 500).",
        "lotcalc_result": (
            "🧮 *Position Size Calculation* — {pair}\n\n"
            "💰 Balance: `{balance}` USD\n"
            "🎯 Risk level: {risk_pct}% (`{risk_amount}` USD)\n"
            "📏 Entry–SL distance: `{distance}`\n\n"
            "📦 *Suggested size:* `{units}` units\n\n"
            "_This is a simplified estimate. Your broker's lot/contract "
            "rules may differ — check the specification before trading._"
        ),
        "no_active_signal": "⚠️ Get a signal first from \"Get Signal\", then calculate position size.",
    },
}


def t(lang: str, key: str, **kwargs) -> str:
    """Berilgan til va kalit uchun matnni qaytaradi, kerak bo'lsa
    placeholder'larni almashtiradi."""
    lang = lang if lang in LOCALES else "uz"
    text = LOCALES[lang].get(key, LOCALES["uz"].get(key, key))
    if kwargs:
        text = text.format(**kwargs)
    return text
