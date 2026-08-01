"""Barcha inline klaviaturalar shu yerda yig'ilgan."""

from telegram import InlineKeyboardButton, InlineKeyboardMarkup

from app.locales import t
from app.signals import PAIR_DISPLAY


def language_kb() -> InlineKeyboardMarkup:
    rows = [
        [InlineKeyboardButton("🇺🇿 O'zbekcha", callback_data="lang:uz")],
        [InlineKeyboardButton("🇷🇺 Русский", callback_data="lang:ru")],
        [InlineKeyboardButton("🇬🇧 English", callback_data="lang:en")],
    ]
    return InlineKeyboardMarkup(rows)


def main_menu_kb(lang: str) -> InlineKeyboardMarkup:
    rows = [
        [InlineKeyboardButton(t(lang, "menu_signal"), callback_data="menu:signal")],
        [InlineKeyboardButton(t(lang, "menu_market"), callback_data="menu:market")],
        [
            InlineKeyboardButton(t(lang, "menu_favorites"), callback_data="menu:favorites"),
            InlineKeyboardButton(t(lang, "menu_settings"), callback_data="menu:settings"),
        ],
        [
            InlineKeyboardButton(t(lang, "menu_alerts"), callback_data="menu:alerts"),
            InlineKeyboardButton(t(lang, "menu_stats"), callback_data="menu:stats"),
        ],
        [
            InlineKeyboardButton(t(lang, "menu_help"), callback_data="menu:help"),
            InlineKeyboardButton(t(lang, "menu_about"), callback_data="menu:about"),
        ],
    ]
    return InlineKeyboardMarkup(rows)


def back_kb(lang: str, target: str = "menu:main") -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup([[InlineKeyboardButton(t(lang, "back"), callback_data=target)]])


def pairs_kb(lang: str, favorites: list[str] | None = None) -> InlineKeyboardMarkup:
    favorites = favorites or []
    rows = []
    for display_pair in PAIR_DISPLAY.values():
        star = "⭐️ " if display_pair in favorites else ""
        rows.append([
            InlineKeyboardButton(f"{star}{display_pair}", callback_data=f"signal:{display_pair}")
        ])
    rows.append([InlineKeyboardButton(t(lang, "back"), callback_data="menu:main")])
    return InlineKeyboardMarkup(rows)


def signal_result_kb(lang: str, pair: str, is_favorite: bool, show_lotcalc: bool = False) -> InlineKeyboardMarkup:
    fav_label = "❌ " + t(lang, "menu_favorites") if is_favorite else "⭐ " + t(lang, "menu_favorites")
    rows = [
        [InlineKeyboardButton("🔄 " + t(lang, "menu_signal"), callback_data=f"signal:{pair}")],
        [InlineKeyboardButton(fav_label, callback_data=f"fav:{pair}")],
    ]
    if show_lotcalc:
        rows.append([InlineKeyboardButton(t(lang, "menu_lotcalc"), callback_data=f"lotcalc:{pair}")])
        rows.append([InlineKeyboardButton(t(lang, "menu_add_alert"), callback_data=f"alertpair:{pair}")])
    rows.append([InlineKeyboardButton(t(lang, "back"), callback_data="menu:signal")])
    return InlineKeyboardMarkup(rows)


def alerts_menu_kb(lang: str) -> InlineKeyboardMarkup:
    rows = [
        [InlineKeyboardButton(t(lang, "menu_add_alert"), callback_data="menu:addalert")],
        [InlineKeyboardButton(t(lang, "menu_my_alerts"), callback_data="menu:myalerts")],
        [InlineKeyboardButton(t(lang, "back"), callback_data="menu:main")],
    ]
    return InlineKeyboardMarkup(rows)


def alert_pairs_kb(lang: str) -> InlineKeyboardMarkup:
    rows = []
    for display_pair in PAIR_DISPLAY.values():
        rows.append([InlineKeyboardButton(display_pair, callback_data=f"alertpair:{display_pair}")])
    rows.append([InlineKeyboardButton(t(lang, "back"), callback_data="menu:alerts")])
    return InlineKeyboardMarkup(rows)


def alerts_list_kb(lang: str, alerts: list[dict]) -> InlineKeyboardMarkup:
    rows = []
    for a in alerts:
        rows.append([
            InlineKeyboardButton(f"❌ {a['pair']} · {a['target']}", callback_data=f"alertdel:{a['id']}")
        ])
    rows.append([InlineKeyboardButton(t(lang, "back"), callback_data="menu:alerts")])
    return InlineKeyboardMarkup(rows)


def settings_kb(lang: str, user: dict) -> InlineKeyboardMarkup:
    notif_label = t(lang, "settings_notify_on") if user["notifications"] else t(lang, "settings_notify_off")
    risk_label = t(lang, f"risk_{user['risk']}")
    rows = [
        [InlineKeyboardButton(t(lang, "settings_language"), callback_data="menu:changelang")],
        [InlineKeyboardButton(t(lang, "settings_risk", risk=risk_label), callback_data="menu:risk")],
        [InlineKeyboardButton(notif_label, callback_data="toggle:notify")],
        [InlineKeyboardButton(t(lang, "back"), callback_data="menu:main")],
    ]
    return InlineKeyboardMarkup(rows)


def risk_kb(lang: str) -> InlineKeyboardMarkup:
    rows = [
        [InlineKeyboardButton(t(lang, "risk_low"), callback_data="risk:low")],
        [InlineKeyboardButton(t(lang, "risk_medium"), callback_data="risk:medium")],
        [InlineKeyboardButton(t(lang, "risk_high"), callback_data="risk:high")],
        [InlineKeyboardButton(t(lang, "back"), callback_data="menu:settings")],
    ]
    return InlineKeyboardMarkup(rows)
