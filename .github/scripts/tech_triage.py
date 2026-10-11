#!/usr/bin/env python3
"""Create a deterministic technical incident checklist without AI/API calls."""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
from pathlib import Path
import re
import sys

CATEGORIES = {
    "flow-access": {
        "label": "Google Flow — доступ/завантаження",
        "checks": [
            "Записати точний текст помилки та час із часовим поясом.",
            "Перевірити, чи працюють інші сайти та чи відкривається Flow після одного перезавантаження.",
            "Порівняти з окремим чистим профілем/іншим підтримуваним браузером, не очищаючи дані без потреби.",
            "Якщо збій відтворюється незалежно від браузера, перевірити офіційні повідомлення сервісу й ескалувати з доказами.",
        ],
    },
    "flow-generation": {
        "label": "Google Flow — генерація не стартує/помилка",
        "checks": [
            "Зберегти промпт і референси; не змінювати канон під час діагностики.",
            "Перевірити точний текст помилки, доступ/квоту та стан завантаження референсів.",
            "Якщо немає явної помилки доступу/квоти, перевірити мінімальний тестовий промпт лише якщо це виправдано за квотою.",
            "Якщо мінімальний тест працює, додавати складність до промпта по одному чиннику.",
        ],
    },
    "prompt-start-frame": {
        "label": "Промпт / Start Frame / візуальна безперервність",
        "checks": [
            "Зіставити результат із затвердженим CANON, референсом і останнім успішним кадром.",
            "Назвати один конкретний дефект: персонаж, одяг, дія, камера, фон, композиція або безперервність.",
            "Уточнити одну групу вимог у промпті; не переписувати все одночасно.",
            "Повторити порівнянний тест і записати, що змінилося.",
        ],
    },
    "audio-dialogue": {
        "label": "Аудіо / діалог / власник репліки",
        "checks": [
            "Звірити точний текст репліки із затвердженим сценарієм і явно позначити мовця.",
            "Перевірити наявність аудіопотоку в експортованому файлі через Studio Video QA.",
            "Якщо репліки плутаються, ізолювати одну коротку репліку в контрольованому тесті, якщо квота дозволяє.",
            "Не вважати наявність аудіопотоку доказом правильного тексту чи мовця.",
        ],
    },
    "video-export": {
        "label": "Файл / експорт / відтворення",
        "checks": [
            "Визначити, чи проблема виникає до завантаження, під час нього чи вже у файлі.",
            "Перевірити розмір файлу, доступне місце на диску та відтворення локально.",
            "Запустити Studio Video QA на доступному файлі; перевірити report.md і report.json.",
            "Зберегти оригінал; не публікувати приватне відео заради діагностики.",
        ],
    },
    "browser-performance": {
        "label": "Браузер / продуктивність",
        "checks": [
            "Перевірити, чи проблема лише в Flow або також в інших сайтах/відео.",
            "Перевірити завантаження CPU/RAM і наявність завислих вкладок перед зміною налаштувань.",
            "Порівняти з чистим профілем або іншим браузером; не видаляти всі дані браузера без плану входу назад.",
            "Вимикати розширення по одному лише тоді, коли порівняння вказує на можливий конфлікт.",
        ],
    },
    "github-automation": {
        "label": "GitHub / Studio automation",
        "checks": [
            "Записати посилання на workflow run, commit SHA та точний крок, який упав.",
            "Відкрити лог невдалого кроку й відрізнити помилку скрипта від проблеми дозволів/сервісу.",
            "Повторити лише безпечний і відтворюваний тест; не зливати PR як спосіб обходу помилки.",
            "Виправлення оформити в гілці, додати/оновити тест і дочекатися зеленого CI.",
        ],
    },
    "other": {
        "label": "Інша технічна проблема",
        "checks": [
            "Описати очікуваний результат і фактичну поведінку.",
            "Визначити, чи проблема повторюється, та зафіксувати мінімальні кроки відтворення.",
            "Змінювати один чинник за раз і записувати результат кожного тесту.",
            "Якщо потрібен доступ до зовнішнього сервісу, позначити це як зовнішній блокер, а не як виправлену помилку.",
        ],
    },
}

PRIORITIES = {
    "P0": "Критично: ризик втрати даних або компрометації облікового запису. Зупинити небезпечні дії.",
    "P1": "Блокер: основна робота повністю зупинена. Потрібна швидка локалізація та ескалація.",
    "P2": "Частковий збій: не працює окрема сцена, функція або експорт.",
    "P3": "Незручність або планова оптимізація.",
}

SECRET_PATTERNS = (
    re.compile(r"(?i)(bearer\s+)[A-Za-z0-9._~+/=-]+"),
    re.compile(r"(?i)(api[_ -]?key\s*[:=]\s*)\S+"),
    re.compile(r"(?i)(password\s*[:=]\s*)\S+"),
    re.compile(r"(?i)(token\s*[:=]\s*)\S+"),
    re.compile(r"(?i)(https?://)\\S+"),
)


def redact(text: str) -> str:
    """Redact obvious credential-like strings before writing the report."""
    cleaned = text
    for pattern in SECRET_PATTERNS:
        cleaned = pattern.sub(r"\1[REDACTED]", cleaned)
    return cleaned


def build_report(category: str, priority: str, symptom: str, project: str, stage: str) -> str:
    if category not in CATEGORIES:
        raise ValueError(f"Unknown category: {category}")
    if priority not in PRIORITIES:
        raise ValueError(f"Unknown priority: {priority}")
    safe_symptom = redact(symptom.strip()) or "Опис симптома не надано."
    safe_project = redact(project.strip()) or "Не вказано"
    safe_stage = redact(stage.strip()) or "Не вказано"
    item = CATEGORIES[category]
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    lines = [
        "# Технічний звіт інциденту",
        "",
        f"- Створено: {timestamp}",
        f"- Категорія: {item['label']}",
        f"- Пріоритет: {priority}",
        f"- Проєкт/сцена: {safe_project}",
        f"- Етап: {safe_stage}",
        "",
        "## Симптом",
        "",
        safe_symptom,
        "",
        "## Значення пріоритету",
        "",
        PRIORITIES[priority],
        "",
        "## Контрольний список діагностики",
        "",
    ]
    lines.extend(f"{index}. {check}" for index, check in enumerate(item["checks"], start=1))
    lines.extend(
        [
            "",
            "## Фіксація результату",
            "",
            "- Підтверджена причина: не встановлена на етапі автоматичного тріажу.",
            "- Виконані перевірки та результати: заповнити після фактичного виконання.",
            "- Виправлення: не виконувалося автоматично.",
            "- Повторний тест: BLOCKED — очікує фактичних результатів перевірок.",
            "- Наступний крок: виконати першу перевірку, яка розрізняє можливі причини; зафіксувати доказ.",
            "",
            "## Межі",
            "",
            "Цей звіт сформовано детермінованим скриптом без AI/API. Він не підключається до Google Flow, не бачить акаунт/екран і не підтверджує причину без результатів перевірок. Не додавайте паролі, cookies, токени чи приватні URL.",
            "",
        ]
    )
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--category", choices=sorted(CATEGORIES), required=True)
    parser.add_argument("--priority", choices=sorted(PRIORITIES), default="P2")
    parser.add_argument("--symptom", required=True, help="Short symptom description; do not include secrets.")
    parser.add_argument("--project", default="Не вказано")
    parser.add_argument("--stage", default="Не вказано")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)

    report = build_report(args.category, args.priority, args.symptom, args.project, args.stage)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(report, encoding="utf-8")
    print(f"TECH TRIAGE: PASS — report written to {args.output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
