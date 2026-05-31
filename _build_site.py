#!/usr/bin/env python3
"""Генерация страниц портфолио из works-data.json"""
import json
import os
import re
import shutil

from works_catalog import get_works_by_discipline

ROOT = os.path.dirname(os.path.abspath(__file__))

CATEGORY_ORDER = ["lr", "pr", "sr", "isr", "vsr", "report"]
CATEGORY_META = {
    "lr": ("ЛР", "Лабораторные работы"),
    "pr": ("ПР", "Практические работы"),
    "sr": ("СР", "Самостоятельные работы"),
    "isr": ("ИСР", "Инвариантная самостоятельная работа"),
    "vsr": ("ВСР", "Вариативная самостоятельная работа"),
    "report": ("", "Отчёты и зачёты"),
}

ICONS = {
    "programming": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="16 18 22 12 16 6"/><polyline points="8 6 2 12 8 18"/></svg>',
    "informatics": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="3" width="20" height="14" rx="2"/><line x1="8" y1="21" x2="16" y2="21"/><line x1="12" y1="17" x2="12" y2="21"/></svg>',
    "it": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="12 2 2 7 12 12 22 7 12 2"/><polyline points="2 17 12 22 22 17"/><polyline points="2 12 12 17 22 12"/></svg>',
    "math": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="5" y1="9" x2="19" y2="9"/><line x1="5" y1="15" x2="19" y2="15"/><line x1="9" y1="5" x2="9" y2="19"/><line x1="15" y1="5" x2="15" y2="19"/></svg>',
    "physics": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="3"/><ellipse cx="12" cy="12" rx="10" ry="4"/><ellipse cx="12" cy="12" rx="10" ry="4" transform="rotate(60 12 12)"/><ellipse cx="12" cy="12" rx="10" ry="4" transform="rotate(120 12 12)"/></svg>',
    "algebra": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 20l8-16 8 16"/><line x1="7" y1="14" x2="17" y2="14"/></svg>',
    "stats": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="18" y1="20" x2="18" y2="10"/><line x1="12" y1="20" x2="12" y2="4"/><line x1="6" y1="20" x2="6" y2="14"/></svg>',
    "modeling": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16z"/></svg>',
    "datascience": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21.21 15.89A10 10 0 1 1 8 2.83"/><path d="M22 12A10 10 0 0 0 12 2v10z"/></svg>',
    "database": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M21 12c0 1.66-4 3-9 3s-9-1.34-9-3"/><path d="M3 5v14c0 1.66 4 3 9 3s9-1.34 9-3V5"/></svg>',
    "hardware": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="4" y="4" width="16" height="16" rx="2"/><rect x="9" y="9" width="6" height="6"/></svg>',
    "practice": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="4 17 10 11 4 5"/><line x1="12" y1="19" x2="20" y2="19"/></svg>',
    "os": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="3" width="20" height="8" rx="2"/><rect x="2" y="13" width="20" height="8" rx="2"/></svg>',
    "management": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 7V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v2"/></svg>',
    "graphics": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="2"/><circle cx="8.5" cy="8.5" r="1.5"/><polyline points="21 15 16 10 5 21"/></svg>',
    "business": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><polyline points="9 22 9 12 15 12 15 22"/></svg>',
    "applied": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 2l3.09 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l6.91-1.01L12 2z"/></svg>',
    "network": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="2"/><path d="M16.24 7.76a6 6 0 0 1 0 8.49"/><path d="M7.76 7.76a6 6 0 0 0 0 8.49"/></svg>',
    "docs": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/></svg>',
    "engineering": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><polygon points="16.24 7.76 14.12 14.12 7.76 16.24 9.88 9.88 16.24 7.76"/></svg>',
    "analytics": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="23 6 13.5 15.5 8.5 10.5 1 18"/><polyline points="17 6 23 6 23 12"/></svg>',
    "ml": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M9.5 2A2.5 2.5 0 0 1 12 4.5v15a2.5 2.5 0 0 1-4.96.44L2 10"/><path d="M14.5 2A2.5 2.5 0 0 0 12 4.5v15a2.5 2.5 0 0 0 4.96.44L22 10"/></svg>',
    "elearning": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="23 7 16 12 23 17 23 7"/><rect x="1" y="5" width="15" height="14" rx="2"/></svg>',
    "security": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>',
    "project": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M9 11l3 3L22 4"/><path d="M21 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11"/></svg>',
    "hr": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M16 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="8.5" cy="7" r="4"/></svg>',
    "evaluation": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M16 4h2a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h2"/><rect x="8" y="2" width="8" height="4" rx="1"/></svg>',
    "library": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/></svg>',
    "research": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M10 2v7.31"/><path d="M14 9.3V2"/><path d="M8.5 2h7"/><path d="M14 9.3a6.5 6.5 0 1 1-4 0"/></svg>',
    "social": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><line x1="2" y1="12" x2="22" y2="12"/></svg>',
    "specs": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/></svg>',
    "practice_study": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 10v6M2 10l10-5 10 5-10 5z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/></svg>',
    "practice_tech": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/></svg>',
    "practice_prod": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 7V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v2"/></svg>',
    "practice_nir": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M10 2v7.31"/><path d="M14 9.3V2"/><path d="M8.5 2h7"/><path d="M14 9.3a6.5 6.5 0 1 1-4 0"/></svg>',
    "practice_diploma": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 10v6M2 10l10-5 10 5-10 5z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/><path d="M12 22v-5"/></svg>',
    "kursovye": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/></svg>',
    "practice_section": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 7V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v2"/></svg>',
    "kursovye_section": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/></svg>',
    "file": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/></svg>',
    "cloud": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M18 10h-1.26A8 8 0 1 0 9 20h9a5 5 0 0 0 0-10z"/></svg>',
    "link_ext": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg>',
}

SPECIAL_ICONS = {
    "practice-study": "practice_study",
    "practice-tech": "practice_tech",
    "practice-prod": "practice_prod",
    "practice-nir": "practice_nir",
    "practice-diploma": "practice_diploma",
}


def slugify(text: str) -> str:
    text = text.lower().replace("ё", "е")
    text = re.sub(r"[^a-z0-9а-я]+", "-", text, flags=re.IGNORECASE)
    return text.strip("-") or "item"


def filter_works_with_urls(works) -> dict:
    """Оставляет только работы с реальной ссылкой."""
    if not isinstance(works, dict):
        return {}
    filtered = {}
    for cat, items in works.items():
        if not isinstance(items, list):
            continue
        kept = [
            w
            for w in items
            if isinstance(w, dict)
            and str(w.get("url", "")).strip().startswith("http")
        ]
        if kept:
            filtered[cat] = kept
    return filtered


def load_data():
    with open(os.path.join(ROOT, "works-data.json"), encoding="utf-8") as f:
        data = json.load(f)
    catalog = get_works_by_discipline()
    for course_slug, course in data["courses"].items():
        kept_discs = []
        for disc in course["disciplines"]:
            key = (course_slug, disc["title"])
            works = filter_works_with_urls(catalog.get(key, {}))
            if count_works(works) == 0:
                continue
            disc["works"] = works
            kept_discs.append(disc)
        course["disciplines"] = kept_discs
    data["practice"] = [
        p for p in data.get("practice", []) if cloud_url(p.get("cloud_url", "")).startswith("http")
    ]
    data["kursovye"] = [
        k for k in data.get("kursovye", []) if cloud_url(k.get("cloud_url", "")).startswith("http")
    ]
    return data


def count_works(works) -> int:
    if isinstance(works, list):
        return len(works)
    if isinstance(works, dict):
        return sum(len(items) for items in works.values() if isinstance(items, list))
    return 0


def format_work_label(category: str, work: dict) -> str:
    prefix, _ = CATEGORY_META.get(category, ("", ""))
    num = work.get("num", "")
    title = work.get("title", "").strip()
    if prefix and num:
        return f"{prefix}-{num}" if not title else f"{prefix}-{num}. {title}"
    if num:
        return str(num) if not title else f"{num}. {title}"
    return title or "Работа"


def works_sections_html(works) -> str:
    if isinstance(works, list):
        works = {}
    if not works or count_works(works) == 0:
        return """        <div class="works-empty">
            <div class="works-empty__icon">{icon}</div>
            <p class="works-empty__title">Работы пока не добавлены</p>
            <p class="works-empty__text">Материалы появятся здесь после публикации</p>
        </div>""".format(icon=icon_svg("file"))

    sections = []
    for cat in CATEGORY_ORDER:
        items = works.get(cat, [])
        if not items:
            continue
        _, section_title = CATEGORY_META[cat]
        list_items = []
        for w in items:
            label = format_work_label(cat, w)
            url = w.get("url", "#")
            if url == "#" and w.get("original"):
                url = w["original"]
            if not str(url).startswith("http"):
                continue
            ext = ' target="_blank" rel="noopener noreferrer"'
            list_items.append(f"""                <li class="work-item">
                    <a href="{url}" class="work-item__link"{ext}>
                        <span class="work-item__icon">{icon_svg("file")}</span>
                        <span class="work-item__body">
                            <span class="work-item__title">{label}</span>
                        </span>
                        <span class="work-item__arrow">→</span>
                    </a>
                </li>""")
        sections.append(f"""        <section class="works-category">
            <h2 class="works-category__title">{section_title}</h2>
            <ul class="works-list">
{chr(10).join(list_items)}
            </ul>
        </section>""")
    return "\n".join(sections)


def icon_svg(key: str) -> str:
    return ICONS.get(key, ICONS["file"])


def plural_disciplines(n: int) -> str:
    if n % 10 == 1 and n % 100 != 11:
        return "дисциплина"
    if 2 <= n % 10 <= 4 and (n % 100 < 10 or n % 100 >= 20):
        return "дисциплины"
    return "дисциплин"


def cloud_url(url: str) -> str:
    return url.strip() if url and url.strip() else "#"


def header_nav(depth: int, works_active: bool = False, home_active: bool = False) -> str:
    prefix = "../" * depth
    projects_href = f"{prefix}projects/" if depth >= 1 else "projects/"
    home_cls = " active" if home_active else ""
    works_cls = " active" if works_active else ""
    badge = '<span class="nav-badge">6</span>' if works_active else ""
    return f"""                <nav class="main-nav">
                    <ul class="nav-menu">
                        <li class="nav-item{home_cls}">
                            <a href="{prefix}" class="nav-link"><span class="nav-text">Главная</span></a>
                        </li>
                        <li class="nav-item{works_cls}">
                            <a href="{projects_href}" class="nav-link">
                                <span class="nav-text">Работы</span>
                                {badge}
                            </a>
                        </li>
                    </ul>
                </nav>"""


def page_html(
    depth: int,
    title: str,
    breadcrumbs_html: str,
    body: str,
    works_active: bool = True,
    home_active: bool = False,
) -> str:
    prefix = "../" * depth
    static = f"{prefix}static/"
    return f"""<!doctype html>
<html lang="ru">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} — Киняев Илья</title>
    <link rel="stylesheet" href="{static}style.css">
    <link rel="icon" href="{static}favicon.webp" type="image/x-icon">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');
    </style>
</head>
<body>
    <div class="container">
        <header class="header">
            <div class="header-content">
                <div class="logo-section">
                    <div class="avatar"><div class="avatar-initial">ИК</div></div>
                    <div class="header-text">
                        <h1 class="site-title">Илья Киняев</h1>
                        <p class="site-subtitle">Студент • Разработчик • Создатель</p>
                    </div>
                </div>
{header_nav(depth, works_active, home_active)}
                <button class="mobile-menu-btn" aria-label="Открыть меню"><span></span><span></span><span></span></button>
            </div>
        </header>
        <main class="main-content">
            <div class="page-container">
{breadcrumbs_html}
{body}
            </div>
        </main>
        <footer class="footer">
            <div class="footer-content">
                <div class="footer-info">
                    <div class="footer-logo">ИК</div>
                    <div class="footer-text">
                        <h3>Киняев Илья</h3>
                        <p>Портфолио студента-разработчика</p>
                    </div>
                </div>
                <div class="footer-bottom">
                    <p>&copy; 2025 Киняев Илья</p>
                    <p class="footer-tech">Создано с помощью Lektor и Python</p>
                </div>
            </div>
        </footer>
    </div>
</body>
</html>
"""


def breadcrumb_sep() -> str:
    return """<svg class="breadcrumb-separator" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="9 18 15 12 9 6"></polyline></svg>"""


def breadcrumbs(depth: int, items: list) -> str:
    """items: list of (label, href|None) — None = current page"""
    prefix = "../" * depth
    parts = []
    parts.append(f"""                        <li class="breadcrumb-item">
                            <a href="{prefix}" class="breadcrumb-link">
                                <svg class="breadcrumb-icon" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                                    <path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"></path>
                                    <polyline points="9 22 9 12 15 12 15 22"></polyline>
                                </svg>
                                Главная
                            </a>
                            {breadcrumb_sep()}
                        </li>""")
    for label, href in items[:-1]:
        parts.append(f"""                        <li class="breadcrumb-item">
                            <a href="{href}" class="breadcrumb-link">{label}</a>
                            {breadcrumb_sep()}
                        </li>""")
    label, _ = items[-1]
    parts.append(f"""                        <li class="breadcrumb-item">
                            <span class="breadcrumb-current" aria-current="page">{label}</span>
                        </li>""")
    return f"""                <nav class="breadcrumbs-nav" aria-label="Навигационная цепочка">
                    <ol class="breadcrumbs-list">
{chr(10).join(parts)}
                    </ol>
                </nav>"""


def discipline_card(href: str, title: str, icon: str, wide: bool = False, external: bool = False, badge: str = "", cta: str = "Смотреть работы →") -> str:
    wide_cls = " discipline-card--wide" if wide else ""
    ext_cls = " discipline-card--external" if external else ""
    ext_attrs = ' target="_blank" rel="noopener noreferrer"' if external else ""
    badge_html = ""
    if badge:
        prod = " discipline-card__badge--production" if badge == "Производственная" else ""
        badge_html = f'<span class="discipline-card__badge{prod}">{badge}</span>\n                '
    icon_cls = icon if "-" in icon else icon
    svg_key = SPECIAL_ICONS.get(icon_cls, icon)
    return f"""            <a href="{href}" class="discipline-card{wide_cls}{ext_cls}"{ext_attrs}>
                <div class="discipline-card__icon discipline-card__icon--{icon_cls}">
                    {icon_svg(svg_key)}
                </div>
                {badge_html}<h3 class="discipline-card__title">{title}</h3>
                <span class="discipline-card__cta">{cta}</span>
            </a>"""


def write(path: str, content: str):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


def build_course_page(course_slug: str, course: dict):
    title = course["title"]
    disciplines = course["disciplines"]
    depth = 2
    works_href = "../"
    cards = []
    for d in disciplines:
        slug = slugify(d["title"])
        href = f"{slug}/"
        cards.append(discipline_card(href, d["title"], d["icon"]))

    n = len(disciplines)
    body = f"""                {breadcrumbs(depth, [("Работы", works_href), (title, None)])}
                <header class="page-header">
                    <h1 class="page-title">{title}</h1>
                </header>
    <div class="page-content page-content--disciplines">
        <p class="disciplines-intro">Выберите дисциплину — {n} {plural_disciplines(n)} за курс</p>
        <div class="disciplines-grid">
{chr(10).join(cards)}
        </div>
    </div>"""
    write(
        os.path.join(ROOT, "projects", course_slug, "index.html"),
        page_html(depth, title, "", body),
    )


def build_discipline_page(course_slug: str, course: dict, disc: dict):
    course_title = course["title"]
    title = disc["title"]
    slug = slugify(title)
    works = disc.get("works", {})
    depth = 3
    works_href = "../../"
    n = count_works(works)
    intro = f"Выложенные работы — {n} {('работа' if n == 1 else 'работы' if 2 <= n <= 4 else 'работ')}" if n else "Список выложенных работ по дисциплине"

    body = f"""                {breadcrumbs(depth, [
        ("Работы", works_href),
        (course_title, f"../"),
        (title, None),
    ])}
                <header class="page-header page-header--discipline">
                    <div class="discipline-header">
                        <div class="discipline-card__icon discipline-card__icon--{disc['icon']} discipline-header__icon">
                            {icon_svg(disc['icon'])}
                        </div>
                        <div>
                            <h1 class="page-title">{title}</h1>
                            <p class="page-description">{intro}</p>
                        </div>
                    </div>
                </header>
    <div class="page-content page-content--works">
{works_sections_html(works)}
    </div>"""
    write(
        os.path.join(ROOT, "projects", course_slug, slug, "index.html"),
        page_html(depth, title, "", body),
    )


def build_projects_index(data: dict):
    depth = 1
    prefix = "../"
    course_cards = []
    for slug, course in data["courses"].items():
        num = slug[0]
        n = len(course["disciplines"])
        course_cards.append(f"""                        <a href="{slug}/" class="course-card course-card--{num}">
                            <span class="course-card__number">{num}</span>
                            <span class="course-card__title">{course['title']}</span>
                            <span class="course-card__meta">{n} {plural_disciplines(n)}</span>
                            <span class="course-card__arrow">Открыть →</span>
                        </a>""")
    n_practice = len(data["practice"])
    n_kursovye = len(data["kursovye"])
    body = f"""                <header class="page-header">
                    <h1 class="page-title">Работы</h1>
                    <p class="page-description">Выберите раздел: дисциплины по курсам, практика или курсовые работы</p>
                </header>
                <div class="page-content page-content--courses">
                    <div class="works-sections">
                        <section class="works-section">
                            <h2 class="works-section__title">Дисциплины по курсам</h2>
                            <div class="courses-grid">
{chr(10).join(course_cards)}
                            </div>
                        </section>
                        <section class="works-section">
                            <h2 class="works-section__title">Практика</h2>
                            <div class="special-grid">
                                <a href="practice/" class="special-card special-card--practice">
                                    <div class="special-card__icon">{icon_svg("practice_section")}</div>
                                    <span class="special-card__title">Практика</span>
                                    <span class="special-card__meta">{n_practice} видов практики</span>
                                    <span class="special-card__arrow">Открыть →</span>
                                </a>
                            </div>
                        </section>
                        <section class="works-section">
                            <h2 class="works-section__title">Курсовые работы</h2>
                            <div class="special-grid">
                                <a href="kursovye/" class="special-card special-card--kursovye">
                                    <div class="special-card__icon">{icon_svg("kursovye_section")}</div>
                                    <span class="special-card__title">Курсовые</span>
                                    <span class="special-card__meta">{n_kursovye} курсовые работы</span>
                                    <span class="special-card__arrow">Открыть →</span>
                                </a>
                            </div>
                        </section>
                    </div>
                </div>"""
    write(os.path.join(ROOT, "projects", "index.html"), page_html(depth, "Работы", "", body))


def build_practice_page(data: dict):
    depth = 2
    works_href = "../"
    cards = []
    for p in data["practice"]:
        url = cloud_url(p.get("cloud_url", ""))
        badge = p.get("badge", "")
        prod_badge = badge == "Производственная"
        badge_cls = " discipline-card__badge--production" if prod_badge else ""
        cards.append(
            discipline_card(
                url,
                p["title"],
                p["icon_class"],
                wide=True,
                external=True,
                badge=badge,
                cta="Открыть в облаке ↗",
            )
        )
    n = len(data["practice"])
    body = f"""                {breadcrumbs(depth, [("Работы", works_href), ("Практика", None)])}
                <header class="page-header">
                    <h1 class="page-title">Практика</h1>
                    <p class="page-description">Нажмите на карточку — откроется папка в облачном хранилище</p>
                </header>
    <div class="page-content page-content--disciplines">
        <p class="disciplines-intro">Выберите вид практики — {n} направлений</p>
        <div class="disciplines-grid">
{chr(10).join(cards)}
        </div>
    </div>"""
    write(os.path.join(ROOT, "projects", "practice", "index.html"), page_html(depth, "Практика", "", body))


def build_kursovye_page(data: dict):
    depth = 2
    works_href = "../"
    cards = []
    for k in data["kursovye"]:
        url = cloud_url(k.get("cloud_url", ""))
        cards.append(
            discipline_card(
                url,
                k["title"],
                "kursovye",
                wide=True,
                external=True,
                badge="Курсовая работа",
                cta="Открыть в облаке ↗",
            )
        )
    n = len(data["kursovye"])
    body = f"""                {breadcrumbs(depth, [("Работы", works_href), ("Курсовые", None)])}
                <header class="page-header">
                    <h1 class="page-title">Курсовые работы</h1>
                    <p class="page-description">Нажмите на карточку — откроется работа в облачном хранилище</p>
                </header>
    <div class="page-content page-content--disciplines">
        <p class="disciplines-intro">Выберите курсовую — {n} работы</p>
        <div class="disciplines-grid">
{chr(10).join(cards)}
        </div>
    </div>"""
    write(os.path.join(ROOT, "projects", "kursovye", "index.html"), page_html(depth, "Курсовые работы", "", body))


def clean_old_discipline_dirs(course_slug: str, keep_slugs: set):
    course_dir = os.path.join(ROOT, "projects", course_slug)
    if not os.path.isdir(course_dir):
        return
    for name in os.listdir(course_dir):
        path = os.path.join(course_dir, name)
        if name == "index.html":
            continue
        if os.path.isdir(path) and name not in keep_slugs:
            try:
                shutil.rmtree(path)
            except OSError as e:
                print(f"Warning: could not remove {path}: {e}")


def main():
    data = load_data()
    build_projects_index(data)
    build_practice_page(data)
    build_kursovye_page(data)

    for course_slug, course in data["courses"].items():
        build_course_page(course_slug, course)
        slugs = set()
        for disc in course["disciplines"]:
            slug = slugify(disc["title"])
            slugs.add(slug)
            build_discipline_page(course_slug, course, disc)
        clean_old_discipline_dirs(course_slug, slugs)

    print("Site built successfully.")


if __name__ == "__main__":
    main()
