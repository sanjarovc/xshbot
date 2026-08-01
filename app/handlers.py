"""Botning barcha handler funksiyalari: /start, tugma bosishlar va h.k."""

import logging

from telegram import Update
from telegram.constants import ParseMode
from telegram.ext import ContextTypes

from app import keyboards as kb
from app import storage
from app.charts import build_signal_chart
from app.locales import t
from app.signals import (
    get_signal, get_market_overview, get_current_price,
    SignalError, PAIR_DISPLAY,
)

logger = logging.getLogger(__name__)

RISK_PERCENT_MAP = {"low": 1.0, "medium": 2.0, "high": 3.0}


def _lang_of(user_id: int) -> str:
    user = storage.get_user(user_id)
    return user["lang"] or "uz"


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = storage.get_user(update.effective_user.id)
    if user["lang"] is None:
        await update.message.reply_text(
            t("uz", "choose_language"),
            reply_markup=kb.language_kb(),
        )
    else:
        await _send_main_menu(update.effective_chat.id, update.effective_user, context, user["lang"])


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    lang = _lang_of(update.effective_user.id)
    await update.message.reply_text(
        t(lang, "help_text"),
        parse_mode=ParseMode.MARKDOWN,
        reply_markup=kb.back_kb(lang),
    )


async def _send_main_menu(chat_id, tg_user, context, lang, edit_message=None):
    text = t(lang, "welcome", name=tg_user.first_name or "")
    if edit_message is not None:
        await edit_message.edit_text(text, parse_mode=ParseMode.MARKDOWN, reply_markup=kb.main_menu_kb(lang))
    else:
        await context.bot.send_message(chat_id, text, parse_mode=ParseMode.MARKDOWN, reply_markup=kb.main_menu_kb(lang))


async def on_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data
    user_id = update.effective_user.id
    user = storage.get_user(user_id)
    lang = user["lang"] or "uz"

    # ---- Til tanlash ----
    if data.startswith("lang:"):
        new_lang = data.split(":", 1)[1]
        storage.update_user(user_id, lang=new_lang)
        await query.edit_message_text(t(new_lang, "language_set"))
        await _send_main_menu(update.effective_chat.id, update.effective_user, context, new_lang)
        return

    # ---- Asosiy menyu ----
    if data == "menu:main":
        await _send_main_menu(None, update.effective_user, context, lang, edit_message=query.message)
        return

    if data == "menu:changelang":
        await query.edit_message_text(t(lang, "choose_language"), reply_markup=kb.language_kb())
        return

    if data == "menu:signal":
        await query.edit_message_text(
            t(lang, "choose_pair"),
            reply_markup=kb.pairs_kb(lang, favorites=user["favorites"]),
        )
        return

    if data == "menu:settings":
        await query.edit_message_text(
            t(lang, "settings_title"),
            parse_mode=ParseMode.MARKDOWN,
            reply_markup=kb.settings_kb(lang, user),
        )
        return

    if data == "menu:risk":
        await query.edit_message_text(t(lang, "choose_risk"), reply_markup=kb.risk_kb(lang))
        return

    if data == "menu:help":
        await query.edit_message_text(
            t(lang, "help_text"), parse_mode=ParseMode.MARKDOWN, reply_markup=kb.back_kb(lang)
        )
        return

    if data == "menu:about":
        await query.edit_message_text(
            t(lang, "about_text"), parse_mode=ParseMode.MARKDOWN, reply_markup=kb.back_kb(lang)
        )
        return

    if data == "menu:alerts":
        await query.edit_message_text(
            t(lang, "alerts_intro"), parse_mode=ParseMode.MARKDOWN, reply_markup=kb.alerts_menu_kb(lang)
        )
        return

    if data == "menu:addalert":
        await query.edit_message_text(t(lang, "alert_choose_pair"), reply_markup=kb.alert_pairs_kb(lang))
        return

    if data == "menu:myalerts":
        alerts = user.get("alerts", [])
        if not alerts:
            await query.edit_message_text(t(lang, "alert_list_empty"), reply_markup=kb.alerts_menu_kb(lang))
            return
        lines = [t(lang, "alert_list_title"), ""]
        for a in alerts:
            emoji = "📈" if a["direction"] == "above" else "📉"
            direction_label = t(lang, f"direction_{a['direction']}")
            lines.append(t(lang, "alert_item", emoji=emoji, pair=a["pair"], target=a["target"], direction=direction_label))
        await query.edit_message_text(
            "\n".join(lines), parse_mode=ParseMode.MARKDOWN, reply_markup=kb.alerts_list_kb(lang, alerts)
        )
        return

    # ---- Ogohlantirish uchun juftlik tanlandi -> narx kiritishni so'raymiz ----
    if data.startswith("alertpair:"):
        pair = data.split(":", 1)[1]
        current = get_current_price(pair)
        context.user_data["awaiting"] = "alert_price"
        context.user_data["awaiting_pair"] = pair
        current_str = current if current is not None else "?"
        await query.edit_message_text(
            t(lang, "alert_ask_price", pair=pair, current=current_str),
            parse_mode=ParseMode.MARKDOWN,
        )
        return

    # ---- Ogohlantirishni o'chirish ----
    if data.startswith("alertdel:"):
        alert_id = data.split(":", 1)[1]
        storage.remove_alert(user_id, alert_id)
        updated = storage.get_user(user_id)
        alerts = updated.get("alerts", [])
        if not alerts:
            await query.edit_message_text(t(lang, "alert_list_empty"), reply_markup=kb.alerts_menu_kb(lang))
        else:
            lines = [t(lang, "alert_list_title"), ""]
            for a in alerts:
                emoji = "📈" if a["direction"] == "above" else "📉"
                direction_label = t(lang, f"direction_{a['direction']}")
                lines.append(t(lang, "alert_item", emoji=emoji, pair=a["pair"], target=a["target"], direction=direction_label))
            await query.edit_message_text(
                "\n".join(lines), parse_mode=ParseMode.MARKDOWN, reply_markup=kb.alerts_list_kb(lang, alerts)
            )
        return

    # ---- Lot hajmini hisoblash -> depozitni so'raymiz ----
    if data.startswith("lotcalc:"):
        pair = data.split(":", 1)[1]
        context.user_data["awaiting"] = "lot_balance"
        context.user_data["awaiting_pair"] = pair
        await query.edit_message_text(t(lang, "lotcalc_ask_balance"))
        return

    if data == "menu:stats":
        await _show_market_overview(query, lang)
        return

    if data == "menu:market":
        await _show_market_overview(query, lang)
        return

    if data == "menu:favorites":
        favs = user["favorites"]
        if not favs:
            await query.edit_message_text(t(lang, "favorites_empty"), reply_markup=kb.back_kb(lang))
        else:
            await query.edit_message_text(
                t(lang, "favorites_title"),
                parse_mode=ParseMode.MARKDOWN,
                reply_markup=kb.pairs_kb(lang, favorites=favs),
            )
        return

    # ---- Risk darajasini o'rnatish ----
    if data.startswith("risk:"):
        risk = data.split(":", 1)[1]
        storage.update_user(user_id, risk=risk)
        risk_label = t(lang, f"risk_{risk}")
        await query.edit_message_text(t(lang, "risk_saved", risk=risk_label), reply_markup=kb.back_kb(lang, "menu:settings"))
        return

    # ---- Bildirishnomalarni yoqish/o'chirish ----
    if data == "toggle:notify":
        storage.update_user(user_id, notifications=not user["notifications"])
        updated_user = storage.get_user(user_id)
        await query.edit_message_text(
            t(lang, "settings_title"),
            parse_mode=ParseMode.MARKDOWN,
            reply_markup=kb.settings_kb(lang, updated_user),
        )
        return

    # ---- Sevimlilarga qo'shish/olib tashlash ----
    if data.startswith("fav:"):
        pair = data.split(":", 1)[1]
        added = storage.toggle_favorite(user_id, pair)
        key = "added_favorite" if added else "removed_favorite"
        await context.bot.send_message(update.effective_chat.id, t(lang, key, pair=pair))
        return

    # ---- Signal olish ----
    if data.startswith("signal:"):
        pair = data.split(":", 1)[1]
        chat_id = update.effective_chat.id
        loading_msg = await context.bot.send_message(chat_id, t(lang, "fetching_signal", pair=pair))
        try:
            await query.message.delete()
        except Exception:
            pass
        await _send_signal(loading_msg, context, chat_id, user_id, lang, pair, user["risk"])
        return


async def _send_signal(loading_message, context, chat_id, user_id, lang, pair, risk):
    try:
        result = get_signal(pair, risk=risk)
    except SignalError as e:
        logger.warning("Signal error for %s: %s", pair, e)
        await loading_message.edit_text(t(lang, "error_fetch"), reply_markup=kb.back_kb(lang, "menu:signal"))
        return

    trend_emoji = {"up": "📈", "down": "📉", "flat": "➖"}[result.trend]
    trend_text = t(lang, f"trend_{result.trend}")
    confidence_text = t(lang, f"confidence_{result.confidence}")

    if result.signal_type == "NEUTRAL":
        text = t(
            lang, "signal_neutral_card",
            pair=result.pair, trend_emoji=trend_emoji, trend=trend_text, rsi=result.rsi,
        )
    else:
        signal_label = t(lang, "signal_buy" if result.signal_type == "BUY" else "signal_sell")
        text = t(
            lang, "signal_card",
            pair=result.pair, signal_type=signal_label, trend_emoji=trend_emoji, trend=trend_text,
            rsi=result.rsi, confidence=confidence_text, entry=result.entry, sl=result.sl,
            tp1=result.tp1, tp2=result.tp2, rr=result.rr if result.rr else "-", time=result.timestamp,
        )

    text += t(lang, "disclaimer")

    user = storage.get_user(user_id)
    is_favorite = pair in user["favorites"]
    show_lotcalc = result.signal_type in ("BUY", "SELL")
    reply_markup = kb.signal_result_kb(lang, pair, is_favorite, show_lotcalc=show_lotcalc)

    # Oldingi "tahlil qilinmoqda..." xabarini o'chirib, o'rniga grafik+matn yuboramiz
    try:
        await loading_message.delete()
    except Exception:
        pass

    try:
        chart_buf = build_signal_chart(result)
        await context.bot.send_photo(
            chat_id=chat_id,
            photo=chart_buf,
            caption=text,
            parse_mode=ParseMode.MARKDOWN,
            reply_markup=reply_markup,
        )
    except Exception as e:
        logger.warning("Chart generation failed for %s: %s", pair, e)
        await context.bot.send_message(
            chat_id=chat_id, text=text, parse_mode=ParseMode.MARKDOWN, reply_markup=reply_markup
        )


async def on_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Foydalanuvchi tugma bosgandan keyin son kiritishi kerak bo'lgan
    holatlarni (ogohlantirish narxi, depozit hajmi) qayta ishlaydi."""
    awaiting = context.user_data.get("awaiting")
    if not awaiting:
        return  # oddiy matn - hech narsa qilmaymiz

    user_id = update.effective_user.id
    lang = _lang_of(user_id)
    raw_text = update.message.text.strip().replace(",", ".")

    try:
        value = float(raw_text)
        if value <= 0:
            raise ValueError
    except ValueError:
        key = "alert_invalid_number" if awaiting == "alert_price" else "lotcalc_invalid"
        await update.message.reply_text(t(lang, key))
        return

    pair = context.user_data.get("awaiting_pair")

    if awaiting == "alert_price":
        current = get_current_price(pair)
        direction = "above" if (current is None or value >= current) else "below"
        alert = storage.add_alert(user_id, pair, value, direction)
        context.user_data.pop("awaiting", None)
        context.user_data.pop("awaiting_pair", None)
        current_str = current if current is not None else "?"
        await update.message.reply_text(
            t(lang, "alert_set_success", pair=pair, target=value, current=current_str),
            parse_mode=ParseMode.MARKDOWN,
        )
        return

    if awaiting == "lot_balance":
        context.user_data.pop("awaiting", None)
        context.user_data.pop("awaiting_pair", None)
        user = storage.get_user(user_id)
        risk = user["risk"]
        try:
            result = get_signal(pair, risk=risk)
        except SignalError:
            await update.message.reply_text(t(lang, "error_fetch"))
            return
        if result.signal_type not in ("BUY", "SELL") or result.sl is None:
            await update.message.reply_text(t(lang, "no_active_signal"))
            return

        risk_pct = RISK_PERCENT_MAP.get(risk, 2.0)
        risk_amount = round(value * risk_pct / 100, 2)
        distance = abs(result.entry - result.sl)
        units = round(risk_amount / distance, 4) if distance > 0 else 0

        await update.message.reply_text(
            t(
                lang, "lotcalc_result",
                pair=pair, balance=value, risk_pct=risk_pct, risk_amount=risk_amount,
                distance=round(distance, 5), units=units,
            ),
            parse_mode=ParseMode.MARKDOWN,
        )
        return


async def _show_market_overview(query, lang):
    results = get_market_overview()
    if not results:
        await query.edit_message_text(t(lang, "error_fetch"), reply_markup=kb.back_kb(lang))
        return

    lines = [t(lang, "market_title"), ""]
    for r in results:
        trend_emoji = {"up": "📈", "down": "📉", "flat": "➖"}[r.trend]
        lines.append(f"{trend_emoji} *{r.pair}*: `{r.entry}`  (RSI {r.rsi})")

    await query.edit_message_text("\n".join(lines), parse_mode=ParseMode.MARKDOWN, reply_markup=kb.back_kb(lang))


async def check_alerts(context: ContextTypes.DEFAULT_TYPE):
    """JobQueue tomonidan davriy ravishda chaqiriladi (main.py ga qarang).
    Barcha foydalanuvchilarning faol ogohlantirishlarini joriy narx bilan
    solishtiradi va tetiklanganlarini yuboradi."""
    users_alerts = storage.get_all_users_with_alerts()
    if not users_alerts:
        return

    price_cache: dict[str, float | None] = {}

    for user_id, alerts in users_alerts.items():
        lang = _lang_of(user_id)
        for alert in list(alerts):
            pair = alert["pair"]
            if pair not in price_cache:
                price_cache[pair] = get_current_price(pair)
            price = price_cache[pair]
            if price is None:
                continue

            triggered = (
                (alert["direction"] == "above" and price >= alert["target"]) or
                (alert["direction"] == "below" and price <= alert["target"])
            )
            if triggered:
                try:
                    await context.bot.send_message(
                        user_id,
                        t(lang, "alert_triggered", pair=pair, target=alert["target"], price=round(price, 5)),
                        parse_mode=ParseMode.MARKDOWN,
                    )
                except Exception as e:
                    logger.warning("Failed to notify user %s: %s", user_id, e)
                storage.remove_alert(user_id, alert["id"])
