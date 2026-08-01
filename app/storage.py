"""Foydalanuvchi sozlamalarini (til, risk darajasi, sevimli juftliklar)
oddiy JSON fayl orqali saqlaydi. Katta foydalanuvchi bazasi uchun buni
SQLite yoki Postgres bilan almashtirish tavsiya etiladi."""

import json
import os
import threading
import time as time_module

_LOCK = threading.Lock()
_DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "users.json")

_DEFAULT_USER = {
    "lang": None,       # "uz" | "ru" | "en"
    "risk": "medium",   # "low" | "medium" | "high"
    "favorites": [],    # ["XAUUSD", ...]
    "notifications": True,
    "alerts": [],        # [{"id": "...", "pair": "XAUUSD", "target": 2050.0, "direction": "above"}]
}


def _ensure_file():
    os.makedirs(os.path.dirname(_DATA_PATH), exist_ok=True)
    if not os.path.exists(_DATA_PATH):
        with open(_DATA_PATH, "w", encoding="utf-8") as f:
            json.dump({}, f)


def _load() -> dict:
    _ensure_file()
    with open(_DATA_PATH, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return {}


def _save(data: dict):
    with open(_DATA_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def get_user(user_id: int) -> dict:
    with _LOCK:
        data = _load()
        user = data.get(str(user_id))
        if user is None:
            user = dict(_DEFAULT_USER)
            data[str(user_id)] = user
            _save(data)
        else:
            # eski foydalanuvchilarda yangi kalitlar bo'lmasligi mumkin
            merged = dict(_DEFAULT_USER)
            merged.update(user)
            user = merged
        return user


def update_user(user_id: int, **fields):
    with _LOCK:
        data = _load()
        user = data.get(str(user_id), dict(_DEFAULT_USER))
        user.update(fields)
        data[str(user_id)] = user
        _save(data)


def add_alert(user_id: int, pair: str, target: float, direction: str) -> dict:
    """direction: 'above' | 'below' — narx shu darajaga yetganda ogohlantiradi."""
    with _LOCK:
        data = _load()
        user = data.get(str(user_id), dict(_DEFAULT_USER))
        alerts = user.get("alerts", [])
        alert = {
            "id": f"{pair}-{int(time_module.time()*1000)}",
            "pair": pair,
            "target": target,
            "direction": direction,
        }
        alerts.append(alert)
        user["alerts"] = alerts
        data[str(user_id)] = user
        _save(data)
        return alert


def remove_alert(user_id: int, alert_id: str):
    with _LOCK:
        data = _load()
        user = data.get(str(user_id), dict(_DEFAULT_USER))
        user["alerts"] = [a for a in user.get("alerts", []) if a["id"] != alert_id]
        data[str(user_id)] = user
        _save(data)


def get_all_users_with_alerts() -> dict:
    """Job-queue uchun: barcha faol ogohlantirishlari bor foydalanuvchilarni
    {user_id: [alert, ...]} ko'rinishida qaytaradi."""
    with _LOCK:
        data = _load()
        return {
            int(uid): u.get("alerts", [])
            for uid, u in data.items()
            if u.get("alerts")
        }


def toggle_favorite(user_id: int, pair: str) -> bool:
    """Juftlikni sevimlilarga qo'shadi yoki olib tashlaydi.
    Qaytaradi: True — qo'shildi, False — olib tashlandi."""
    with _LOCK:
        data = _load()
        user = data.get(str(user_id), dict(_DEFAULT_USER))
        favorites = user.get("favorites", [])
        if pair in favorites:
            favorites.remove(pair)
            added = False
        else:
            favorites.append(pair)
            added = True
        user["favorites"] = favorites
        data[str(user_id)] = user
        _save(data)
        return added
