"""Demonstration package and add-on catalogue for the photographer website."""

from decimal import Decimal, ROUND_HALF_UP


PACKAGE_COPY = {
    "de": {
        "essential": ("Essential", ["Vorgespräch und Planung", "Bis zu 60 Minuten", "Ein Aufnahmeort", "15 bearbeitete Bilder", "Private Online-Galerie"]),
        "story": ("Story", ["Alles aus Essential", "Bis zu 90 Minuten", "10 zusätzliche Bilder", "Ein Outfitwechsel"]),
        "signature": ("Signature", ["Alles aus Story", "Zweiter Aufnahmeort", "10 weitere Bilder", "Galerie innerhalb von 7 Tagen"]),
    },
    "en": {
        "essential": ("Essential", ["Planning call", "Up to 60 minutes", "One location", "15 edited photographs", "Private online gallery"]),
        "story": ("Story", ["Everything in Essential", "Up to 90 minutes", "10 extra photographs", "One outfit change"]),
        "signature": ("Signature", ["Everything in Story", "Second location", "10 more photographs", "Gallery within 7 days"]),
    },
    "ru": {
        "essential": ("Базовый", ["Обсуждение и план съёмки", "До 60 минут", "Одна локация", "15 обработанных фотографий", "Закрытая онлайн-галерея"]),
        "story": ("История", ["Всё из базового пакета", "До 90 минут", "Ещё 10 фотографий", "Одна смена образа"]),
        "signature": ("Расширенный", ["Всё из пакета «История»", "Вторая локация", "Ещё 10 фотографий", "Галерея в течение 7 дней"]),
    },
}

PACKAGE_FEATURES = {
    "portrait": {
        "de": [["Vorgespräch und Planung", "Bis zu 60 Minuten", "Ein Aufnahmeort", "15 bearbeitete Bilder", "Private Online-Galerie"], ["Alles aus Essential", "Bis zu 90 Minuten", "10 zusätzliche Bilder", "Ein Outfitwechsel"], ["Alles aus Story", "Zweiter Aufnahmeort", "10 weitere Bilder", "Galerie innerhalb von 7 Tagen"]],
        "en": [["Planning call", "Up to 60 minutes", "One location", "15 edited photographs", "Private online gallery"], ["Everything in Essential", "Up to 90 minutes", "10 extra photographs", "One outfit change"], ["Everything in Story", "Second location", "10 more photographs", "Gallery within 7 days"]],
        "ru": [["Обсуждение и план съёмки", "До 60 минут", "Одна локация", "15 обработанных фотографий", "Закрытая онлайн-галерея"], ["Всё из базового пакета", "До 90 минут", "Ещё 10 фотографий", "Одна смена образа"], ["Всё из пакета «История»", "Вторая локация", "Ещё 10 фотографий", "Галерея в течение 7 дней"]],
    },
    "event": {
        "de": [["Ablauf kurz abstimmen", "Bis zu 2 Stunden", "Wichtige Momente und Gruppenbilder", "40 bearbeitete Bilder", "Private Online-Galerie"], ["Alles aus Essential", "Bis zu 4 Stunden", "Mehr Raum für Begegnungen und Details", "30 zusätzliche Bilder"], ["Alles aus Story", "Bis zu 6 Stunden", "Ausführliche Reportage", "Auswahl zuerst, Galerie in 7 Tagen"]],
        "en": [["Quick event-planning call", "Up to 2 hours", "Key moments and group photographs", "40 edited photographs", "Private online gallery"], ["Everything in Essential", "Up to 4 hours", "More time for people and details", "30 extra photographs"], ["Everything in Story", "Up to 6 hours", "Extended event story", "Priority selection, gallery in 7 days"]],
        "ru": [["Короткое обсуждение программы", "До 2 часов", "Главные моменты и групповые кадры", "40 обработанных фотографий", "Закрытая онлайн-галерея"], ["Всё из базового пакета", "До 4 часов", "Больше времени на гостей и детали", "Ещё 30 фотографий"], ["Всё из пакета «История»", "До 6 часов", "Расширенный репортаж", "Приоритетный отбор, галерея за 7 дней"]],
    },
    "performance": {
        "de": [["Kurze Abstimmung zum Ablauf", "Bis zu 90 Minuten", "Bühne und ausgewählte Bewegungsserien", "25 bearbeitete Bilder", "Private Online-Galerie"], ["Alles aus Essential", "Bis zu 2,5 Stunden", "Einzel- und Gruppenmotive", "30 zusätzliche Bilder"], ["Alles aus Story", "Bis zu 4 Stunden", "Mehrere Auftritte oder Trainingsblöcke", "Galerie innerhalb von 7 Tagen"]],
        "en": [["Quick schedule briefing", "Up to 90 minutes", "Stage and selected action sequences", "25 edited photographs", "Private online gallery"], ["Everything in Essential", "Up to 2.5 hours", "Individual and group photographs", "30 extra photographs"], ["Everything in Story", "Up to 4 hours", "Several performances or training blocks", "Gallery within 7 days"]],
        "ru": [["Короткое обсуждение программы", "До 90 минут", "Сцена и выбранные серии движения", "25 обработанных фотографий", "Закрытая онлайн-галерея"], ["Всё из базового пакета", "До 2,5 часов", "Индивидуальные и групповые кадры", "Ещё 30 фотографий"], ["Всё из пакета «История»", "До 4 часов", "Несколько выступлений или тренировок", "Галерея в течение 7 дней"]],
    },
    "wedding": {
        "de": [["Persönliches Vorgespräch", "Bis zu 2 Stunden", "Zeremonie und Paarporträts", "50 bearbeitete Bilder", "Private Online-Galerie"], ["Alles aus Essential", "Bis zu 5 Stunden", "Zeremonie, Gäste und wichtige Details", "100 zusätzliche Bilder"], ["Alles aus Story", "Bis zu 8 Stunden", "Ausführliche Reportage des Tages", "Galerie innerhalb von 7 Tagen"]],
        "en": [["Personal planning call", "Up to 2 hours", "Ceremony and couple portraits", "50 edited photographs", "Private online gallery"], ["Everything in Essential", "Up to 5 hours", "Ceremony, guests and key details", "100 extra photographs"], ["Everything in Story", "Up to 8 hours", "Extended story of the day", "Gallery within 7 days"]],
        "ru": [["Личное обсуждение планов", "До 2 часов", "Церемония и портреты пары", "50 обработанных фотографий", "Закрытая онлайн-галерея"], ["Всё из базового пакета", "До 5 часов", "Церемония, гости и важные детали", "Ещё 100 фотографий"], ["Всё из пакета «История»", "До 8 часов", "Расширенный рассказ о дне свадьбы", "Галерея в течение 7 дней"]],
    },
}

ADDON_COPY = {
    "de": {
        "extra_hour": ("Zusätzliche Stunde", "Mehr Zeit für Motive und Ortswechsel."),
        "extra_photos": ("10 zusätzliche bearbeitete Bilder", "Eine größere Auswahl aus der Galerie."),
        "second_location": ("Zusätzlicher Aufnahmeort", "Ein weiterer Ort für die Geschichte."),
        "express_delivery": ("Express-Bearbeitung", "Galerie innerhalb von 5 Tagen."),
        "prints": ("Kleines Druckset", "10 hochwertige Abzüge im Format 13 × 18 cm."),
    },
    "en": {
        "extra_hour": ("Extra shooting hour", "More time for photographs and location changes."),
        "extra_photos": ("10 extra edited photographs", "A wider choice in your gallery."),
        "second_location": ("Additional location", "Add another place to your story."),
        "express_delivery": ("Express editing", "Gallery delivered within 5 days."),
        "prints": ("Small print set", "10 quality prints in 13 × 18 cm format."),
    },
    "ru": {
        "extra_hour": ("Дополнительный час", "Больше времени на кадры и смену локаций."),
        "extra_photos": ("Ещё 10 обработанных фотографий", "Больше кадров на выбор в галерее."),
        "second_location": ("Дополнительная локация", "Ещё одно место для вашей истории."),
        "express_delivery": ("Срочная обработка", "Галерея будет готова в течение 5 дней."),
        "prints": ("Небольшой набор отпечатков", "10 качественных отпечатков размером 13 × 18 см."),
    },
}

ADDON_PRICES_EUR = {
    "portrait": {"extra_hour": Decimal("90"), "extra_photos": Decimal("55"), "second_location": Decimal("65"), "express_delivery": Decimal("75"), "prints": Decimal("45")},
    "event": {"extra_hour": Decimal("120"), "extra_photos": Decimal("50"), "second_location": Decimal("75"), "express_delivery": Decimal("90"), "prints": Decimal("45")},
    "performance": {"extra_hour": Decimal("110"), "extra_photos": Decimal("50"), "second_location": Decimal("70"), "express_delivery": Decimal("85"), "prints": Decimal("45")},
    "wedding": {"extra_hour": Decimal("150"), "extra_photos": Decimal("60"), "second_location": Decimal("90"), "express_delivery": Decimal("110"), "prints": Decimal("65")},
}

DISCOUNT_THRESHOLD_EUR = Decimal("200")
DISCOUNT_RATE = Decimal("0.10")


def category_group(category: str, name: str = "") -> str:
    value = f"{category} {name}".casefold()
    if any(word in value for word in ("wedding", "hochzeit", "свадь")):
        return "wedding"
    if any(word in value for word in ("event", "veranstaltung", "мероприят", "событи")):
        return "event"
    if any(word in value for word in ("dance", "performance", "sport", "танц", "перформ", "спорт")):
        return "performance"
    return "portrait"


def _round_ten(value: Decimal) -> Decimal:
    return (value / Decimal("10")).quantize(Decimal("1"), rounding=ROUND_HALF_UP) * Decimal("10")


def package_prices(minimum: Decimal, maximum: Decimal) -> dict[str, Decimal]:
    span = maximum - minimum
    return {
        "essential": minimum.quantize(Decimal("0.01")),
        "story": min(maximum, max(minimum, _round_ten(minimum + span * Decimal("0.375")))),
        "signature": maximum.quantize(Decimal("0.01")),
    }


def pricing_options(service, language: str = "de") -> dict:
    lang = language if language in PACKAGE_COPY else "de"
    prices = package_prices(service.min_price_eur, service.max_price_eur)
    group = category_group(service.category, service.name)
    features = PACKAGE_FEATURES[group][lang]
    addon_prices = ADDON_PRICES_EUR[group]
    packages = [
        {"code": code, "name": PACKAGE_COPY[lang][code][0], "price_eur": price, "features": features[index]}
        for index, (code, price) in enumerate(prices.items())
    ]
    addons = [
        {"code": code, "name": ADDON_COPY[lang][code][0], "description": ADDON_COPY[lang][code][1], "price_eur": addon_prices[code]}
        for code in addon_prices
    ]
    return {
        "packages": packages,
        "addons": addons,
        "discount": {"threshold_eur": DISCOUNT_THRESHOLD_EUR, "rate_percent": int(DISCOUNT_RATE * 100)},
        "note": {
            "de": "Unverbindlicher Richtpreis. Bei mindestens 200 € Extras werden 10 % auf die Extras abgezogen. Das endgültige Angebot stimmen wir persönlich ab.",
            "en": "Non-binding estimate. Extras totalling at least €200 receive a 10% discount. We will confirm the final offer together.",
            "ru": "Предварительный ориентир. При сумме дополнений от €200 на них действует скидка 10%. Итоговое предложение согласуем лично.",
        }[lang],
    }


def calculate_configuration(service, package_code: str, addon_codes: list[str], language: str = "de") -> dict:
    if len(addon_codes) != len(set(addon_codes)):
        raise ValueError("Duplicate add-ons are not allowed")
    options = pricing_options(service, language)
    package = next((item for item in options["packages"] if item["code"] == package_code), None)
    if package is None:
        raise ValueError("Choose an available package")
    addon_map = {item["code"]: item for item in options["addons"]}
    if any(code not in addon_map for code in addon_codes):
        raise ValueError("One or more add-ons are not available")
    selected = [addon_map[code] for code in addon_codes]
    extras_total = sum((item["price_eur"] for item in selected), Decimal("0"))
    discount = (extras_total * DISCOUNT_RATE if extras_total >= DISCOUNT_THRESHOLD_EUR else Decimal("0")).quantize(Decimal("0.01"))
    total = (package["price_eur"] + extras_total - discount).quantize(Decimal("0.01"))
    return {
        "package_code": package["code"],
        "package_name": package["name"],
        "package_price_eur": package["price_eur"],
        "addons": [{"code": item["code"], "name": item["name"], "price_eur": item["price_eur"]} for item in selected],
        "addons_total_eur": extras_total,
        "discount_eur": discount,
        "estimated_total_eur": total,
    }
