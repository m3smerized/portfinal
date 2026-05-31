#!/usr/bin/env python3
"""Импорт ссылок из spisok_rabot_dlya_ssylok.xlsx → works_catalog.py и works-data.json."""

import json
import re
from collections import defaultdict
from pathlib import Path

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parent
EXCEL_CANDIDATES = [
    ROOT.parent / "spisok_rabot_dlya_ssylok.xlsx",
    Path(r"c:\Users\Tom\OneDrive\Рабочий стол\Домашка\spisok_rabot_dlya_ssylok.xlsx"),
    Path.home() / "Downloads" / "spisok_rabot_dlya_ssylok.xlsx",
]

CAT_MAP = {
    "ЛР": "lr",
    "ПР": "pr",
    "СР": "sr",
    "ИСР": "isr",
    "ВСР": "vsr",
    "ОТЧЁТ": "report",
    "ОТЧЕТ": "report",
}

COURSE_SLUG = {
    "1 курс": ("1course", "1 курс"),
    "2 курс": ("2course", "2 курс"),
    "3 курс": ("3course", "3 курс"),
    "4 курс": ("4course", "4 курс"),
}

CATEGORY_ORDER = ["lr", "pr", "sr", "isr", "vsr", "report"]
PYTHON_DISC = "Программирование Python"

ICON_BY_TITLE = {
    "Информатика": "informatics",
    "Информационные технологии": "it",
    "Информационные технологии в математике": "math",
    "Информационные технологии в физике": "physics",
    "Основы компьютерной алгебры": "algebra",
    "Программирование": "programming",
    "Программирование Python": "programming",
    "Пакет прикладных программ для статистической обработки и анализа данных": "stats",
    "Технологии компьютерного моделирования": "modeling",
    "Анализ данных и основы Data Science": "datascience",
    "Базы Данных": "database",
    "Вычислительная техника": "hardware",
    "Компьютерный практикум": "practice",
    "Операционные системы": "os",
    "IT-менеджмент": "management",
    "Компьютерная графика": "graphics",
    "Основы бизнес-информатики": "business",
    "Прикладные информационные технологии": "applied",
    "Сети и телекоммуникации": "network",
    "ТТПП": "docs",
    "Инженерная графика": "engineering",
    "Информационные технологии и системы бизнес-аналитики": "analytics",
    "Математическое машинное обучение": "ml",
    "Основы машинного обучения": "ml",
    "Основы электронного обучения": "elearning",
    "Защита Информации": "security",
    "IT-рекрутмент": "hr",
    "Информационные технологии оценки персонала": "evaluation",
    "Мировые информационные ресурсы и цифровые библиотеки": "library",
    "Научно-исследовательский проект": "research",
    "Социальные и профессиональные вопросы информатики и ИТ": "social",
    "Языки написания спецификаций": "specs",
    "Управление программными проектами": "project",
}

PRACTICE_META = [
    (
        "Учебная (эксплуатационная)",
        "Учебная",
        "practice-study",
        "practice_study",
    ),
    (
        "Учебная (технологическая (проектно-технологическая))",
        "Учебная",
        "practice-tech",
        "practice_tech",
    ),
    (
        "Производственная (технологическая (проектно-технологическая))",
        "Производственная",
        "practice-prod",
        "practice_prod",
    ),
    (
        "Производственная (научно-исследовательская работа)",
        "Производственная",
        "practice-nir",
        "practice_nir",
    ),
    (
        "Производственная (преддипломная)",
        "Производственная",
        "practice-diploma",
        "practice_diploma",
    ),
]

PRACTICE_TITLE_ALIASES = {
    "Производственная (предддипломная)": "Производственная (преддипломная)",
}


def find_excel() -> Path:
    for p in EXCEL_CANDIDATES:
        if p.is_file():
            return p
    raise FileNotFoundError("Не найден spisok_rabot_dlya_ssylok.xlsx")


def read_rows(path: Path) -> list[dict]:
    wb = load_workbook(path, data_only=True)
    ws = wb.active
    rows = []
    for row in range(2, ws.max_row + 1):
        name = ws.cell(row, 1).value
        url_cell = ws.cell(row, 2)
        url = url_cell.value
        if url_cell.hyperlink:
            url = url_cell.hyperlink.target
        name = str(name).strip() if name else ""
        url = str(url).strip() if url else ""
        rows.append({"name": name, "url": url})
    return rows


def parse_course_disc(parts: list[str]):
    course_part = parts[0].strip()
    disc = parts[1].strip()
    m = re.match(r"(\d+\s*курс)(?:\s+(\d+)\s*сем)?", course_part, re.I)
    if not m:
        return None
    slug, title = COURSE_SLUG.get(m.group(1), (None, None))
    if not slug:
        return None
    sem = m.group(2)
    if sem and "python" in disc.lower():
        disc = PYTHON_DISC
    elif disc == "Программирование 4":
        disc = PYTHON_DISC
    elif disc.lower() == "защита информации":
        disc = "Защита Информации"
    return slug, title, disc, sem


def parse_work(work: str):
    work = work.strip()
    m = re.match(
        r"^(ЛР|ПР|СР|ИСР|ВСР|Отчёт|Отчет)\s+([\d][\d.–—\-]*)(?:\s*[-—–]\s*(.+))?$",
        work,
        re.I,
    )
    if m:
        cat_key = m.group(1).upper().replace("Ё", "Е")
        return CAT_MAP[cat_key], m.group(2).strip(), (m.group(3) or "").strip()
    m2 = re.match(r"^(Отчёт|Отчет)\s+(.+)$", work, re.I)
    if m2:
        return "report", "1", m2.group(2).strip()
    if work.lower() == "lektor":
        return "report", "lektor", ""
    return None


def py_str(s: str) -> str:
    return json.dumps(s, ensure_ascii=False)


def import_data(rows: list[dict]):
    catalog: dict[tuple[str, str], dict[str, list]] = defaultdict(
        lambda: defaultdict(list)
    )
    course_disc_order: dict[str, list[str]] = defaultdict(list)
    practice_urls: dict[str, str] = {}
    kursovye: list[dict] = []

    for row in rows:
        name, url = row["name"], row["url"]
        if not name or not url:
            continue
        if name in ("ПРАКТИКИ", "Курсовые", "ДОБАВИТЬ"):
            continue

        if name.startswith("Учебная (") or name.startswith("Производственная ("):
            canonical = PRACTICE_TITLE_ALIASES.get(name, name)
            practice_urls[canonical] = url
            continue

        if "/" not in name:
            kursovye.append({"title": name, "cloud_url": url})
            continue

        parts = [p.strip() for p in name.split("/")]
        if len(parts) < 3:
            continue
        parsed = parse_course_disc(parts)
        if not parsed:
            print("Пропуск (не разобрано):", name)
            continue
        slug, _course_title, disc, sem = parsed
        work_part = "/".join(parts[2:])
        wp = parse_work(work_part)
        if not wp:
            print("Пропуск (работа):", name)
            continue
        cat, num, title = wp
        if sem:
            title = f"{sem} сем" + (f" — {title}" if title else "")
        key = (slug, disc)
        if disc not in course_disc_order[slug]:
            course_disc_order[slug].append(disc)
        catalog[key][cat].append({"num": num, "title": title, "url": url})

    return catalog, course_disc_order, practice_urls, kursovye


def generate_works_catalog(catalog) -> str:
    lines = [
        '"""Каталог работ по дисциплинам. Сгенерировано import_from_excel.py."""',
        "",
        "",
        'def W(num, title="", original=""):',
        '    item = {"num": str(num), "title": title, "url": original if original else "#"}',
        "    if original:",
        '        item["original"] = original',
        "    return item",
        "",
        "",
        "def get_works_by_discipline():",
        "    return {",
    ]
    for key in sorted(catalog.keys()):
        slug, disc = key
        lines.append(f"        ({py_str(slug)}, {py_str(disc)}): {{")
        works_by_cat = catalog[key]
        for cat in CATEGORY_ORDER:
            items = works_by_cat.get(cat, [])
            if not items:
                continue
            lines.append(f'            "{cat}": [')
            for item in items:
                num, title, url = item["num"], item["title"], item["url"]
                if title:
                    lines.append(
                        f"                W({py_str(num)}, {py_str(title)}, {py_str(url)}),"
                    )
                else:
                    lines.append(f"                W({py_str(num)}, '', {py_str(url)}),")
            lines.append("            ],")
        lines.append("        },")
    lines.append("    }")
    lines.append("")
    return "\n".join(lines) + "\n"


def generate_works_data(course_disc_order, practice_urls, kursovye):
    courses = {}
    for slug, course_title in COURSE_SLUG.values():
        discs = []
        for disc in course_disc_order.get(slug, []):
            icon = ICON_BY_TITLE.get(disc, "file")
            discs.append({"title": disc, "icon": icon, "works": []})
        if discs:
            courses[slug] = {"title": course_title, "disciplines": discs}

    practice = []
    for title, badge, icon_class, icon in PRACTICE_META:
        url = practice_urls.get(title, "")
        if url:
            practice.append(
                {
                    "badge": badge,
                    "title": title,
                    "icon_class": icon_class,
                    "icon": icon,
                    "cloud_url": url,
                }
            )

    kursovye_out = [{"title": k["title"], "cloud_url": k["cloud_url"]} for k in kursovye]

    return {
        "_comment": "Дисциплины и работы с заполненными ссылками. Обновляется import_from_excel.py",
        "courses": courses,
        "practice": practice,
        "kursovye": kursovye_out,
    }


def main():
    excel = find_excel()
    print("Excel:", excel)
    rows = read_rows(excel)
    with_url = sum(1 for r in rows if r["url"])
    print(f"Строк: {len(rows)}, со ссылкой: {with_url}")

    catalog, course_disc_order, practice_urls, kursovye = import_data(rows)

    catalog_path = ROOT / "works_catalog.py"
    catalog_path.write_text(generate_works_catalog(catalog), encoding="utf-8")
    print("Записан", catalog_path)

    data = generate_works_data(course_disc_order, practice_urls, kursovye)
    data_path = ROOT / "works-data.json"
    data_path.write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print("Записан", data_path)
    for slug, course in data["courses"].items():
        print(f"  {slug}: {len(course['disciplines'])} дисциплин")
    print(f"  практика: {len(data['practice'])}")
    print(f"  курсовые: {len(data['kursovye'])}")


if __name__ == "__main__":
    main()
