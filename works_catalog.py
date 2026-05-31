"""Каталог работ по дисциплинам. Сгенерировано import_from_excel.py."""


def W(num, title="", original=""):
    item = {"num": str(num), "title": title, "url": original if original else "#"}
    if original:
        item["original"] = original
    return item


def get_works_by_discipline():
    return {
        ("1course", "Информатика"): {
            "lr": [
                W("1", "Линейные выч. процессы", "https://drive.google.com/file/d/1rhmnRfkgwfIQdlyEBAmq0lrNOk19P99y/view?usp=sharing"),
                W("2", "Детерминированные циклы", "https://drive.google.com/file/d/1zc4TxWTDm93r7XfXFxOglZGPpMtV2azq/view?usp=sharing"),
                W("3", "Численное интегрирование", "https://drive.google.com/file/d/1BEmxMHnRGRY8arf7d_uaeRHZ_QsMhTOd/view?usp=sharing"),
                W("4–5", "Пользовательские функции", "https://drive.google.com/file/d/1x78xsSvXQRnELKO0nW25HloNuUXFCkfQ/view?usp=sharing"),
                W("6", "Циклы по индексу", "https://drive.google.com/file/d/1GnLFpMo_SfCGvK8YSY2iqxpu5hiLJY7o/view?usp=sharing"),
                W("7", "Циклы с управлением по функц", "https://drive.google.com/file/d/1GnLFpMo_SfCGvK8YSY2iqxpu5hiLJY7o/view?usp=sharing"),
                W("8", "Циклы с управлением по фунарг", "https://drive.google.com/file/d/1yZni1W_Mbgu1H0q3btt1pwRMiQXebNG0/view?usp=sharing"),
                W("9", '', "https://drive.google.com/file/d/1EkTUZWYtbSZ0EOLL_xbwb4_owHgDNPqq/view?usp=sharing"),
                W("10", '', "https://drive.google.com/file/d/1NVHIYPK4WlT-0ezsl7Hb2pSaTrAY0U5A/view?usp=sharing"),
                W("11", "Комбинированные ВП", "https://drive.google.com/file/d/1U8TOxh2OphCPwiyMmTOLucT71LqjPwIJ/view?usp=sharing"),
                W("12", "Ступенчатые ЦВП", "https://drive.google.com/file/d/1IQ_wok1t6Q7FklIC2ZmMYIsyZI3tfs3P/view?usp=sharing"),
            ],
            "sr": [
                W("1", "Ср №1", "https://drive.google.com/file/d/1mNB5HCTUmB5xzjZO8vMBOAqWT85nhKp0/view?usp=sharing"),
                W("2", "Ср №2", "https://drive.google.com/file/d/1sS8Ixg8vYodC9tR3XNmypiQSUGRwVA9A/view?usp=sharing"),
                W("3", "СР к ЛР-3", "https://drive.google.com/file/d/14Y34cUQoqIJ-2-WEWwNWPKFTudYwW_34/view?usp=sharing"),
                W("4", "Лекция №3, задание №1", "https://drive.google.com/file/d/1ezKhfyLoU9qOh1VCiPrkD0DgMJnQcS7U/view?usp=sharing"),
                W("5", "Лекция №3, задание №2", "https://drive.google.com/file/d/1_X9rO0jF_j6aVgiTjCIovbJesD_FMACd/view?usp=sharing"),
            ],
        },
        ("1course", "Информационные технологии"): {
            "lr": [
                W("1", '', "https://drive.google.com/file/d/1xbFctLSQBZEr5e80sd37tM_Bedzy1jTu/view?usp=sharing"),
                W("2", '', "https://docs.google.com/document/d/1re_qUvDJWjF-8gxbz9dp0xtO0Kk5FVox/edit?usp=sharing&ouid=116034950503447985781&rtpof=true&sd=true"),
                W("3", '', "https://docs.google.com/document/d/1kCmcSr7KdRDqlOGB8aDrN3WlFfm_DnCW/edit?usp=sharing&ouid=116034950503447985781&rtpof=true&sd=true"),
                W("4", '', "https://drive.google.com/file/d/1Nq6ibRkMswRLMr_60Sl5mLDH1QFsnGZC/view?usp=sharing"),
                W("4.1", "Часть 1", "https://drive.google.com/file/d/13gi8rQbXN5KIBsaGvel4vYNRkZV_7MJq/view?usp=sharing"),
                W("5", '', "https://docs.google.com/presentation/d/16NfWGuOcdvdXpX7TXMRkYlOceKcDvP4E/edit?usp=sharing&ouid=116034950503447985781&rtpof=true&sd=true"),
            ],
        },
        ("1course", "Основы компьютерной алгебры"): {
            "lr": [
                W("1.1", '', "https://drive.google.com/file/d/17X124qckUPET3_H3yB_CJOcLRFNgdpim/view?usp=sharing"),
                W("1.2", '', "https://drive.google.com/file/d/12s1y8jcgnFt3NnizaT1VDgO67YMreXGI/view?usp=sharing"),
                W("1.3", '', "https://drive.google.com/file/d/1HVvdAZQT2UgzhxO37LQlpCXqRFM-yb5h/view?usp=sharing"),
                W("1.4", '', "https://drive.google.com/file/d/12Y-rbCH692StPLllqYyVermvWlQVmFtE/view?usp=sharing"),
                W("2.1", "Математические объекты и их представления", "https://drive.google.com/file/d/1UQUBH8LfW444UMaSzVvjcSiE7s10Qz92/view?usp=sharing"),
                W("3.1", "Системы компьютерной алгебры SciLab", "https://drive.google.com/drive/folders/1cseKeHqgZCVuBltAb7dfjevol69IYutJ?usp=sharing"),
                W("3.2", "Системы компьютерной алгебры SciLab", "https://drive.google.com/drive/folders/1BNRfQYBlbbK86BjnMnYTMEsKfofJgONa?usp=sharing"),
                W("3.3", "Системы компьютерной алгебры SciLab", "https://drive.google.com/drive/folders/1ZUqylR6dbApv9Pdy4NXavUVd9PUMP2e8?usp=sharing"),
            ],
            "isr": [
                W("1.1", '', "https://docs.google.com/document/d/1JRjMnsMsGqYbmVOfSX5yUrNi56znnbMc/edit?usp=sharing&ouid=116034950503447985781&rtpof=true&sd=true"),
                W("1.2", '', "https://docs.google.com/document/d/1iVs_DWbkhuNOE9rcm2G52L0E-A-v2WSk/edit?usp=sharing&ouid=116034950503447985781&rtpof=true&sd=true"),
                W("2.1", '', "https://docs.google.com/presentation/d/1iVgV-Ppcj8-6xZem8wUwtPSnTAN8esnn/edit?usp=sharing&ouid=116034950503447985781&rtpof=true&sd=true"),
                W("2.2", "1 часть", "https://drive.google.com/file/d/1IvZaf_1bMVpvXKVB_ssIWby-URoRhbdO/view?usp=sharing"),
                W("2.3", "2 часть", "https://drive.google.com/file/d/19EZpFP8bPuG4FQKfCiO36EHf8kqrxrS-/view?usp=sharing"),
                W("3.1", '', "https://drive.google.com/file/d/1EfgiGtLk3vL6kvjeTVd1qXsp6TN1qu1_/view?usp=sharing"),
                W("3.2", '', "https://drive.google.com/file/d/1P0KS1bJkgQqOZRe6DNBpaSCCnd1hauPY/view?usp=sharing"),
            ],
            "vsr": [
                W("1", "Тема 2, задание 1-1", "https://docs.google.com/document/d/1ffQ7vIKmTIegU9KWVvgqUDamADliNXgl/edit?usp=sharing&ouid=116034950503447985781&rtpof=true&sd=true"),
                W("2", "Тема 2, задание 2-1, вариант 1", "https://drive.google.com/file/d/1P0KS1bJkgQqOZRe6DNBpaSCCnd1hauPY/view?usp=sharing"),
                W("3", "Тема 2, задание 2-2, вариант 2", "https://drive.google.com/file/d/1UAzJwQVZv87LzL-9V6egumINU3c4h54Y/view?usp=sharing"),
                W("4", "Тема 2, задание 2-3", "https://docs.google.com/document/d/1BKcBNEL4f7fX3bxj-5zSKfonCZxdSwgy/edit?usp=sharing&ouid=116034950503447985781&rtpof=true&sd=true"),
                W("5", "Тема 2, задание 3-1, вариант 1", "https://docs.google.com/document/d/1reF4vqQbGZKjT9CKMw4VbkDgJVxP80b2/edit?usp=sharing&ouid=116034950503447985781&rtpof=true&sd=true"),
                W("6", "Тема 2, задание 3-2, вариант 1", "https://docs.google.com/document/d/1reF4vqQbGZKjT9CKMw4VbkDgJVxP80b2/edit?usp=sharing&ouid=116034950503447985781&rtpof=true&sd=true"),
                W("7", "Тема 2, задание 3-3, вариант 1", "https://docs.google.com/document/d/1pHeI4zBtxirlgKefdaJlWubVglY9Z29T/edit?usp=sharing&ouid=116034950503447985781&rtpof=true&sd=true"),
            ],
        },
        ("1course", "Программирование"): {
            "pr": [
                W("1", '', "https://docs.google.com/document/d/1p0cG6gn-D-X70Ga85Yj_bI0WkTiQ12cc/edit?usp=sharing&ouid=116034950503447985781&rtpof=true&sd=true"),
                W("2", '', "https://docs.google.com/document/d/1tsQwW_hT93R3UxAZ6KC2iAYIh4KheUHg/edit?usp=sharing&ouid=116034950503447985781&rtpof=true&sd=true"),
                W("3", '', "https://docs.google.com/document/d/1OiWqCQNNK91iqoU8cpwQKWEhXDf3apkF/edit?usp=sharing&ouid=116034950503447985781&rtpof=true&sd=true"),
                W("4", '', "https://docs.google.com/document/d/1nylKNHjQH2WQyAiCzWtx5XZcnuZxmCTM/edit?usp=sharing&ouid=116034950503447985781&rtpof=true&sd=true"),
                W("5", '', "https://docs.google.com/document/d/1fqYk8SciMM7pf90oYT-74M9qOaJQNMUR/edit?usp=sharing&ouid=116034950503447985781&rtpof=true&sd=true"),
            ],
        },
        ("2course", "Анализ данных и основы Data Science"): {
            "lr": [
                W("1", '', "https://drive.google.com/file/d/1G7LC9q5Z_vssGkiY9h3urEbdYjsT_i62/view?usp=sharing"),
                W("2", '', "https://drive.google.com/file/d/1fsmUZDpF0Pd-U20n4bySATtjGGzC35IE/view?usp=sharing"),
                W("3", '', "https://docs.google.com/document/d/1E85JB0t97WUA6bk0l2uL_DtEnZCYmCe0/edit?usp=sharing&ouid=116034950503447985781&rtpof=true&sd=true"),
                W("4", '', "https://docs.google.com/document/d/1tXqRhmUDJN9rfcGuS0nTkurGIEDXwRPh/edit?usp=sharing&ouid=116034950503447985781&rtpof=true&sd=true"),
                W("5", '', "https://drive.google.com/file/d/1wHTxEo_FKFi1SmJsobaGzZUKrTkN4C-m/view?usp=sharing"),
                W("6", '', "https://docs.google.com/document/d/1rmLhN4WOicTz3EH26R3Fib9RphCgDIdQ/edit?usp=sharing&ouid=116034950503447985781&rtpof=true&sd=true"),
                W("7", '', "https://drive.google.com/file/d/1AdKMpQmEJfnobV_z-7-Q_wHKmPC-qXT9/view?usp=sharing"),
                W("8", '', "https://drive.google.com/file/d/1fpjCv_3hCzprhcluTF57Jy0lULb9JwLC/view?usp=sharing"),
            ],
            "report": [
                W("1", "МНК, реализация, отчёт", "https://drive.google.com/file/d/14GR_gXs-Ul-4AA6AEH-z5PJ2NpzjNZEK/view?usp=sharing"),
                W("2", "Зачёт", "https://drive.google.com/file/d/1JQhww9bSGLuivYn7UBdu2_cLVDq-hjyZ/view?usp=sharing"),
            ],
        },
        ("2course", "Базы Данных"): {
            "lr": [
                W("1", '', "https://drive.google.com/file/d/1JQhww9bSGLuivYn7UBdu2_cLVDq-hjyZ/view?usp=sharing"),
                W("2", '', "https://drive.google.com/file/d/1eP3YryQTw8Cm0lFwdxGO-O1TdFGadVI6/view?usp=sharing"),
                W("3", '', "https://drive.google.com/file/d/1qzl1LPPQtiI3oq8FOL5JBrNmvftqUwai/view?usp=sharing"),
                W("4", '', "https://drive.google.com/file/d/1kFgRfJTcSs1ZIHiqlal-KZl2L2qaKAUg/view?usp=sharing"),
            ],
        },
        ("2course", "Вычислительная техника"): {
            "lr": [
                W("1", "Лабораторные работы 4–6", "https://docs.google.com/document/d/1xT5Yp5LiWSX6c2DWTknl4CsRVuytfRtq/edit?usp=sharing&ouid=116034950503447985781&rtpof=true&sd=true"),
                W("2", '', "https://drive.google.com/file/d/1nOQ-hxTLTOMIvlyBxtnFmm0Hw3CYylNn/view?usp=sharing"),
                W("3", '', "https://drive.google.com/file/d/1xTBc2MwkV7QFRKDx2AuUv1uL5TLgUVhv/view?usp=sharing"),
                W("4", '', "https://drive.google.com/file/d/1S4r-b-rwVtxfKSjKlA-C3ccogy825tJf/view?usp=sharing"),
                W("5", '', "https://drive.google.com/file/d/1QTxUWAoyYatZh8lBCI4UIhobGgPNRpMj/view?usp=sharing"),
                W("6", '', "https://drive.google.com/file/d/1CdQzhi_VMcefYQIKBr5fY9NyHcgRN9zV/view?usp=sharing"),
                W("7", '', "https://drive.google.com/file/d/144LLhc-gwgSUypVLbpz5ovkcVpDFlkGv/view?usp=sharing"),
                W("8", '', "https://drive.google.com/file/d/1sGcSUOcS2uapJ0r-hj9hR45GSh0VqESc/view?usp=sharing"),
            ],
        },
        ("2course", "Компьютерный практикум"): {
            "lr": [
                W("1", '', "https://drive.google.com/file/d/15_RZFxpcbKxGBdKp3dYR__-9Ve58za7j/view?usp=sharing"),
                W("2", '', "https://drive.google.com/file/d/1GGF2Hdujj89RMIJ7lw9SOqOGG821ByRV/view?usp=sharing"),
                W("3", '', "https://drive.google.com/file/d/1GTD7qHXrWj0HwIErbqaObFB6GNdzV2yI/view?usp=sharing"),
            ],
            "report": [
                W("lektor", '', "https://drive.google.com/file/d/1leH8ufuqF7VjysxDUE2_kNwlU_StlYlX/view?usp=sharing"),
            ],
        },
        ("2course", "Операционные системы"): {
            "lr": [
                W("1", '', "https://drive.google.com/file/d/1CluyAItwlJpk0gufqDXNzvNcxUIdcOd5/view?usp=sharing"),
                W("2", '', "https://drive.google.com/file/d/1U0oH0L81n211iIkfPa_uiGUirlmSKotE/view?usp=sharing"),
                W("3", '', "https://drive.google.com/file/d/1DL6AOxpEOJmO8E2xc1dGdI9-fkCXVSQi/view?usp=sharing"),
                W("4", '', "https://drive.google.com/file/d/18TuD82GT5EL_gNh9DDmYpg7dRm3ichjI/view?usp=sharing"),
                W("5", '', "https://drive.google.com/file/d/12pnyI1tonujvdQhwe-lFx3JUPQl4QoNY/view?usp=sharing"),
                W("6", '', "https://drive.google.com/file/d/1BIU6hq3EbE1lugII45a8A3CetkgtFCTY/view?usp=sharing"),
                W("7", '', "https://drive.google.com/file/d/1PR118bS89N2K3FYpFWymCEUsO429EGhf/view?usp=sharing"),
            ],
        },
        ("2course", "Пакет прикладных программ для статистической обработки и анализа данных"): {
            "lr": [
                W("1", '', "https://docs.google.com/document/d/1fqYk8SciMM7pf90oYT-74M9qOaJQNMUR/edit?usp=sharing&ouid=116034950503447985781&rtpof=true&sd=true"),
                W("2", '', "https://drive.google.com/file/d/18OF0rNIIjM0ktAFlF3x7_MhURNilMQMb/view?usp=sharing"),
                W("3", '', "https://drive.google.com/file/d/1rOQNDefzCY8EECKZGJE8t4A-O_uo-nHN/view?usp=sharing"),
            ],
        },
        ("2course", "Программирование"): {
            "lr": [
                W("1.1", '', "https://drive.google.com/file/d/1rOQNDefzCY8EECKZGJE8t4A-O_uo-nHN/view?usp=sharing"),
                W("1.2", '', "https://drive.google.com/file/d/138o69jIbHSsxl3lR-NWfozJz6FckLzPO/view?usp=sharing"),
            ],
        },
        ("2course", "Технологии компьютерного моделирования"): {
            "lr": [
                W("1–4", '', "https://docs.google.com/spreadsheets/d/197lRbwMXcNYBPX1BIBeX14yrltOSzb8d/edit?usp=sharing&ouid=116034950503447985781&rtpof=true&sd=true"),
                W("5", "Интерполяция", "https://drive.google.com/drive/folders/1HZ1h1NTmP2bvM2z_ppTut7XnOXOzh7fS"),
                W("6", "Стерлинг", "https://docs.google.com/spreadsheets/d/197lRbwMXcNYBPX1BIBeX14yrltOSzb8d/edit?usp=sharing&ouid=116034950503447985781&rtpof=true&sd=true"),
            ],
        },
        ("3course", "IT-менеджмент"): {
            "report": [
                W("1", "Отчёт 1.3", "https://drive.google.com/file/d/1if7MHdaxYnK9vjFqbEhXTPLTFeOpA0Je/view?usp=sharing"),
                W("2", "Отчёт 3.2", "https://drive.google.com/file/d/15RQlYiUB7Rbxdcr40KJm5d9UneC5-5C8/view?usp=sharing"),
                W("3", "Отчёт 3.3", "https://drive.google.com/file/d/1tCmpUz1MKv0IrVe6APCBSmuCYje4RaW9/view?usp=sharing"),
            ],
        },
        ("3course", "Защита Информации"): {
            "lr": [
                W("1", "NUM", "https://drive.google.com/drive/folders/15Te80CazJhwgy6wNl1u-YDnf0OXYAqZt?usp=sharing"),
                W("3", "RSA", "https://drive.google.com/drive/folders/1-zr_UxxnjSCBsI9oK31Hvwl649nsdD2j?usp=sharing"),
                W("4", "Sgnm", "https://drive.google.com/drive/folders/10g17PcMp5Q0prqLxh8zOJGkD0tS1ihzK?usp=sharing"),
                W("8", "Anl", "https://drive.google.com/drive/folders/1PuQhjh1Tz0dWBrcPJ4kVE_z-VihL_hlt?usp=sharing"),
            ],
        },
        ("3course", "Инженерная графика"): {
            "report": [
                W("1", "Задание 1", "https://drive.google.com/file/d/1qo_kgI-yP6ub4XpU_K0oEVqO7PfRdPq8/view?usp=sharing"),
                W("2", "Задание 2", "https://drive.google.com/file/d/1HzKwZOEHAOuZVECygg8mPuJGu5GqN4vJ/view?usp=sharing"),
                W("3", "Задание 3", "https://drive.google.com/file/d/1ttknXp7sgQNsfAzGfpP5-yysnr4KWxzw/view?usp=sharing"),
                W("4", "Задание 7.2", "https://drive.google.com/file/d/1khgCtG3iHQXnqO6HCZMjbZUtgMXRlQzo/view?usp=sharing"),
                W("5", "Задание 7.3", "https://drive.google.com/file/d/1oSCv1QUC1mknqVrNBrchLFBVoBMctULy/view?usp=sharing"),
                W("6", "Задание 7.4", "https://drive.google.com/file/d/1hZ28rmpY1-5eq0_k0BKvOX7g4wH9OsEB/view?usp=sharing"),
            ],
        },
        ("3course", "Информационные технологии и системы бизнес-аналитики"): {
            "lr": [
                W("1", "1–3", "https://drive.google.com/file/d/1DfxjX6JEUroFEg9M-ybUUhEXj1cQJRbg/view?usp=sharing"),
                W("2", "4–5", "https://docs.google.com/document/d/1NSjqqTWHZXCyNc5eU5h_6vg6jmCoOC-P/edit?usp=sharing&ouid=116034950503447985781&rtpof=true&sd=true"),
                W("3", '', "https://drive.google.com/file/d/1kCXtke2aXohPNmDN1up3LyIh24yYJZrU/view?usp=sharing"),
                W("4", '', "https://drive.google.com/file/d/1s12_7HJ1UPND7vCFUljCH9HB3rO-cnOw/view?usp=sharing"),
                W("5", '', "https://drive.google.com/file/d/11FvGhArUvv3ttKfMkh5odL2Rd-wIJ7_W/view?usp=sharing"),
                W("6", '', "https://drive.google.com/file/d/12f9cYHhZOFnjeBp6U_xi1hC2TzO7GbQU/view?usp=sharing"),
            ],
        },
        ("3course", "Компьютерная графика"): {
            "pr": [
                W("1", '', "https://drive.google.com/file/d/1KrMhgHrVZtKFTy1eaPDZl2uMT4DG0EEs/view?usp=sharing"),
                W("2", '', "https://drive.google.com/file/d/1St047cGJlIH4wsjOv_mo2MECalNk4YJd/view?usp=sharing"),
                W("3", '', "https://drive.google.com/file/d/137zT8s4M9BtIiTJar_u07Ff8Am-ufHb-/view?usp=sharing"),
                W("4", '', "https://drive.google.com/file/d/1tHOGhDIBv2JmauxgvM-xm-HcMGtUmGLg/view?usp=sharing"),
                W("5", '', "https://drive.google.com/file/d/1YLAsHrdHCeU-EqkCEFMsY0ymlLwaBBYb/view?usp=sharing"),
                W("6", '', "https://drive.google.com/file/d/1X0KRJELpIwTlXVqSLTRSNLSeiQYv3gMF/view?usp=sharing"),
                W("7", '', "https://drive.google.com/file/d/1Y9llgoo8YbkMAD3FZWClkzobvjwrePny/view?usp=sharing"),
                W("8", '', "https://drive.google.com/file/d/1vfWQa355Kcdd1Dnpkk7vqT0aCglXRAdb/view?usp=sharing"),
            ],
        },
        ("3course", "Математическое машинное обучение"): {
            "lr": [
                W("1", '', "https://drive.google.com/file/d/12f9cYHhZOFnjeBp6U_xi1hC2TzO7GbQU/view?usp=sharing"),
                W("2", "Свёрточные нейронные сети", "https://drive.google.com/file/d/1f2IxlFPZfqYH1SVfEkhcmQYWQ99Q-cH_/view?usp=sharing"),
                W("3", '', "https://drive.google.com/file/d/1BGdhtkvdrDGXbc4PLOZXoo8Ss2qhY052/view?usp=sharing"),
                W("4", "Глубинное обучение", "https://drive.google.com/file/d/1KmHdsmc0V8tEWEPVzM44SWTLioqpi2FM/view?usp=sharing"),
            ],
        },
        ("3course", "Основы бизнес-информатики"): {
            "lr": [
                W("2", "1–2", "https://drive.google.com/file/d/1FXN-nDz7W7j1v4qwW61AOtVdWEgY310Q/view?usp=sharing"),
                W("3", '', "https://drive.google.com/file/d/1UKxR3baKUYuJepEU9wTdtO0X77H2GO6k/view?usp=sharing"),
                W("4", '', "https://drive.google.com/file/d/13O_Yzzr7g7CdARowgrxu5PtyuhTwN14c/view?usp=sharing"),
                W("5", '', "https://drive.google.com/file/d/1R7nmkjLg_i8C9b8z6Fuf7CqlvQdMS9MZ/view?usp=sharing"),
                W("6", "5.1", "https://drive.google.com/file/d/1LA6jJfcAaU9trLu8IxrMInb79KCi95mf/view?usp=sharing"),
                W("7", "5.1–5.2", "https://drive.google.com/file/d/1hJh4M2fZ7CKFZME6nYSa6rgAUUWy0lsV/view?usp=sharing"),
            ],
        },
        ("3course", "Основы машинного обучения"): {
            "lr": [
                W("1", '', "https://drive.google.com/file/d/17oCaajxPOYG1Zrvq8dnmGaIQhSTJZ-AN/view?usp=sharing"),
                W("2", '', "https://drive.google.com/file/d/1k4hELZmmaHbrqk-0Lpz-uOre3C8Y_5tb/view?usp=sharing"),
                W("3", '', "https://drive.google.com/file/d/1Y3pdkxazpnx6-u1tvJGe3u99NbK_uXmC/view?usp=sharing"),
                W("4", '', "https://drive.google.com/file/d/13vkExBN64KS3sPU_-EonZtTdOiItJpWW/view?usp=sharing"),
            ],
            "pr": [
                W("1", '', "https://drive.google.com/file/d/1MuOuxzcosclGGbfrtZIlxEr9QyTSjiLP/view?usp=sharing"),
                W("2", '', "https://drive.google.com/file/d/1TTlwoxFqopMJFZkB0gcmUPPia-wwUqgV/view?usp=sharing"),
            ],
        },
        ("3course", "Прикладные информационные технологии"): {
            "lr": [
                W("1", '', "https://drive.google.com/drive/folders/1sj9Ozoz8oGpiptwzi3MVgOnojCKsFBYK?usp=sharing"),
                W("2", '', "https://drive.google.com/drive/folders/1p6b0M__cRaZBG94G7_jfcGuCjOmHfPkn?usp=sharing"),
                W("3", '', "https://drive.google.com/drive/folders/1-easHMjjMLyKxpjX6KPAYNHtSRcp5T7-?usp=sharing"),
            ],
            "report": [
                W("1", "Скринкаст: установка Docker и запуск сайта/Node-приложения", "https://drive.google.com/file/d/1HdglxLNsursbw1qm1g2tjY45wlEfmc_l/view?usp=sharing"),
            ],
        },
        ("3course", "Программирование Python"): {
            "lr": [
                W("1", "6 сем", "https://github.com/m3smerized/prog6lr1"),
                W("2", "6 сем", "https://github.com/m3smerized/prog6lr2"),
                W("3", "6 сем", "https://github.com/m3smerized/prog6lr6"),
                W("4", "6 сем", "https://github.com/m3smerized/prog6lr8"),
                W("1", "5 сем", "https://github.com/m3smerized/prog5lr3"),
                W("2", "5 сем", "https://github.com/m3smerized/prog5lr4"),
                W("3", "5 сем", "https://github.com/m3smerized/prog5lr5"),
                W("4", "5 сем", "https://github.com/m3smerized/prog5lr6"),
                W("5", "5 сем", "https://github.com/m3smerized/prog5lr7"),
                W("6", "5 сем", "https://github.com/m3smerized/prog5lr8"),
                W("7", "5 сем", "https://github.com/m3smerized/prog5lr9"),
            ],
        },
        ("3course", "ТТПП"): {
            "lr": [
                W("1", "Тема 0", "https://docs.google.com/document/d/1aVIccdJqUt6sy0jdmvVeYm_akI2SLnCR/edit?usp=sharing&ouid=116034950503447985781&rtpof=true&sd=true"),
                W("2", "Тема 1", "https://drive.google.com/file/d/1XSFijGXZFcrErARE05POcOc_qMN4Np-b/view?usp=sharing"),
            ],
            "isr": [
                W("1", "Тема 1", "https://drive.google.com/file/d/1LvOuM0fbwYyAWZfPZo2bQu-CD4SMQhCo/view?usp=sharing"),
                W("2", "1.2, тема 1", "https://docs.google.com/document/d/17ULDA9FJrAsbykRRQgihK9mFm7vEhSUH/edit?usp=sharing&ouid=116034950503447985781&rtpof=true&sd=true"),
            ],
            "vsr": [
                W("1", "Тема 1", "https://drive.google.com/file/d/1NQkHpufMDiGGu9bJWWSDm3mJ9ifwUf_v/view?usp=sharing"),
            ],
        },
        ("4course", "IT-рекрутмент"): {
            "lr": [
                W("1", "1–2", "https://drive.google.com/file/d/1QarbPSlr_OhB_aWQZFxUfFWpFj1Vy18W/view?usp=sharing"),
                W("2", '', "https://drive.google.com/file/d/1DW3Mfa39Ec5OnFnT4c10i88IWD8CRMgj/view?usp=sharing"),
                W("3", '', "https://drive.google.com/file/d/1fwVZQF3mRNrShbNjBxqRlUhloXi1ThQr/view?usp=sharing"),
                W("4", '', "https://drive.google.com/file/d/1mmWmPIqT5Xhkn_c1iIo3BNslPFtDNj5A/view?usp=sharing"),
                W("5", '', "https://drive.google.com/file/d/1g2LcbE9c5vbAd0HqT0Vz_LZMFPt1famD/view?usp=sharing"),
                W("6", '', "https://docs.google.com/presentation/d/1f9wyDddcZJ2QtiJmEuRmm9ngylm07nYg/edit?usp=sharing&ouid=116034950503447985781&rtpof=true&sd=true"),
            ],
        },
        ("4course", "Информационные технологии оценки персонала"): {
            "lr": [
                W("1", "1–2", "https://drive.google.com/file/d/1gRaaoqiDXoMuoXBsUkb1ooLEVYfnJH9i/view?usp=sharing"),
                W("2", "3–4", "https://drive.google.com/file/d/1p4JxU2tIZcnAtnYI0ZBSVFiRNjiNFg-q/view?usp=sharing"),
                W("3", "5–6", "https://drive.google.com/file/d/19p4R1_-BxZMuUKlP-EeTPNU9BWIsfb9X/view?usp=sharing"),
                W("4", '', "https://drive.google.com/file/d/12skHQNDDgpQahEYvZ_4zv4xmRHV60J-6/view?usp=sharing"),
                W("5", '', "https://drive.google.com/file/d/1HJNiA1FmI5nlHyC1wJkCNrmcU3dh7wug/view?usp=sharing"),
            ],
        },
        ("4course", "Мировые информационные ресурсы и цифровые библиотеки"): {
            "isr": [
                W("2", '', "https://docs.google.com/presentation/d/1ZgH4dCB2za5XykmzLn45rUOgGWB9KLqt/edit?usp=sharing&ouid=116034950503447985781&rtpof=true&sd=true"),
                W("3.1", '', "https://drive.google.com/file/d/1NuDUIGA3P9Q5mN5xQDvAHUf906deqVsi/view?usp=sharing"),
                W("3.2", '', "https://docs.google.com/presentation/d/1kYcH9BJRzJXi10HeBwSJPsKoPjNjB-Y3/edit?usp=sharing&ouid=116034950503447985781&rtpof=true&sd=true"),
                W("4", '', "https://drive.google.com/file/d/1wyksW0rgFD0SEH6LLEXPG04d8UILeNdJ/view?usp=sharing"),
                W("5", '', "https://drive.google.com/file/d/1wgkQKpyXJWuDRjnMAj_baVH_KoHeIWTU/view?usp=sharing"),
                W("6", '', "https://drive.google.com/file/d/1-FKCihUBFMjwMYfDmZLbvDAV2avyq7RC/view?usp=sharing"),
                W("7", '', "https://drive.google.com/file/d/1eLpftrmjTOSaUJ6ob--0f6wC5men03_l/view?usp=sharing"),
                W("8", '', "https://drive.google.com/file/d/1azDfB44kZLF4p9x1ETUeIww7rzGqT3Z_/view?usp=sharing"),
                W("9", '', "https://drive.google.com/file/d/1SuStgPcqHw9XKmrEFVfp0jxwJeqwbqnQ/view?usp=sharing"),
            ],
            "vsr": [
                W("1", '', "https://drive.google.com/file/d/1FZvIx4NaT1r0RPsDS-G_21AKhUfNFsML/view?usp=sharing"),
                W("3", '', "https://drive.google.com/file/d/1_xnGeMkwvZgRF2lHQzvp-DIbnuN7yFJo/view?usp=sharing"),
                W("4", '', "https://docs.google.com/presentation/d/1XarhsJC6SBzUC7wSY6r1VZVNsIdL4s5y/edit?usp=sharing&ouid=116034950503447985781&rtpof=true&sd=true"),
                W("5", '', "https://drive.google.com/file/d/1QjVRvhA6MLXyQinCiVYUpKly-8yOcIiC/view?usp=sharing"),
                W("6", '', "https://drive.google.com/file/d/1KWMKE8op5VQnIIOqcpuSqm-05WSKntg0/view?usp=sharing"),
                W("7", '', "https://docs.google.com/presentation/d/1jLB1Y7uGETf4SK46_NZmbwLHx1VHeddv/edit?usp=sharing&ouid=116034950503447985781&rtpof=true&sd=true"),
                W("8", '', "https://drive.google.com/file/d/1pl9jyj2PQXne2EgLgMkPnp76iv7bMvZK/view?usp=sharing"),
                W("9", '', "https://drive.google.com/file/d/13zG0763xbl65nNUz0EksBrl7BRDun5z5/view?usp=sharing"),
                W("10", '', "https://drive.google.com/file/d/1yS_KxSCfomTLCtJvJJ4FpHHvrrq9-wgV/view?usp=sharing"),
            ],
        },
        ("4course", "Научно-исследовательский проект"): {
            "report": [
                W("1", "Задание 1.1", "https://drive.google.com/file/d/1NhbTCzPM1Ij1_9581CMUEZjOG0CppRRP/view?usp=sharing"),
                W("2", "Задание 1.2", "https://drive.google.com/file/d/1jgFNGS7ncQ8cyqADcexJflSqKTjrHpkK/view?usp=sharing"),
                W("3", "Задание 1.3", "https://drive.google.com/file/d/1WI0zzalWQgsuXzeUu13Sx2euh1xSjy3G/view?usp=sharing"),
                W("4", "Задание 1.4", "https://docs.google.com/presentation/d/1Af1tU1qF1w9Yoy6thnPscAiADUucSN8R/edit?usp=sharing&ouid=116034950503447985781&rtpof=true&sd=true"),
                W("5", "Задание 3.1", "https://drive.google.com/file/d/1JBqfCPirA5qmkenbaCl1vlODMbRhVDAw/view?usp=sharing"),
                W("6", "Задание 3.2", "https://drive.google.com/file/d/1pvf9fGvVnEl4xtxystbcBeZo9pN4EoIr/view?usp=sharing"),
                W("7", "Задание 5.1", "https://docs.google.com/presentation/d/1OxmT2vyHLYeIxVw7nRdSq4lz6mO4esOP/edit?usp=sharing&ouid=116034950503447985781&rtpof=true&sd=true"),
                W("8", "Задание 6.1", "https://drive.google.com/file/d/1NiucZ66W4LrsbkfBo3d2geAhN9wVH1-U/view?usp=sharing"),
                W("9", "Задание 6.2", "https://drive.google.com/file/d/1ud0ByDWb8pETEH8Ect0fu7mBxDgjFjk7/view?usp=sharing"),
                W("10", "Задание 6.3", "https://drive.google.com/file/d/15CqffEdgu93DWvuQCFAb_9inY2cbTRrN/view?usp=sharing"),
                W("11", "Задание 7.1", "https://drive.google.com/file/d/1rrNWRv9s_HWXlSevwPS9Qkd6Yzb1itvT/view?usp=sharing"),
                W("12", "Задание 7.2", "https://drive.google.com/file/d/1YNGx61-jxQ-y-fVrN-0sMAEUWXsjtfsj/view?usp=sharing"),
                W("13", "Задание 7.3", "https://drive.google.com/file/d/1jFi53DvGwHO6fDqjMiM2vuMpuy3wO3ik/view?usp=sharing"),
            ],
        },
        ("4course", "Программирование Python"): {
            "lr": [
                W("1", '', "https://github.com/m3smerized/prog7lr1"),
                W("2", '', "https://github.com/m3smerized/prog7lr2"),
                W("3", '', "https://github.com/m3smerized/prog7lr3"),
                W("4", '', "https://github.com/m3smerized/prog7lr4"),
                W("5", '', "https://github.com/m3smerized/prog7lr5"),
                W("6", '', "https://github.com/m3smerized/prog7lr6"),
                W("7", '', "https://github.com/m3smerized/prog7lr7"),
                W("8", '', "https://github.com/m3smerized/prog7lr8"),
            ],
        },
        ("4course", "Социальные и профессиональные вопросы информатики и ИТ"): {
            "isr": [
                W("4", '', "https://drive.google.com/file/d/1cNPXuMrCjtE_XizJG23RvOr6rYSuxR7m/view?usp=sharing"),
                W("6", '', "https://drive.google.com/file/d/1jZa1s4M8ljxmngz6ynVQiXqYRM7diu2m/view?usp=sharing"),
                W("7", '', "https://drive.google.com/file/d/1YU0agwEL30_0mVVLbvqDzOiMO2QS60V9/view?usp=sharing"),
                W("8", '', "https://drive.google.com/file/d/1hXdCN7AiwkuefgqVFFawT_qiAp6RH8xy/view?usp=sharing"),
                W("9", '', "https://drive.google.com/file/d/1EXvh6QyVouIZ3cMPlKrMWpRpCEEkEMBt/view?usp=sharing"),
                W("10", '', "https://drive.google.com/file/d/1jysH7VNBrWR6iN_7tmedr45LgZ8I7jRn/view?usp=sharing"),
                W("11", '', "https://drive.google.com/file/d/1VoWWnyXj5q_kR3iqJdSUipn47y-oLTN3/view?usp=sharing"),
                W("12", '', "https://drive.google.com/file/d/1s1oV4GJuPWoLknSnSOV-VpguLjN4F1K7/view?usp=sharing"),
            ],
            "vsr": [
                W("4.1", '', "https://docs.google.com/document/d/1FK1TDFRs8PYiaq_vp8IeAvlwW88u6pAW/edit?usp=sharing&ouid=116034950503447985781&rtpof=true&sd=true"),
                W("6", '', "https://drive.google.com/file/d/102MjnX1AO2PDqoWbSENXbpm8lcuS70Nm/view?usp=sharing"),
                W("7.2", '', "https://drive.google.com/file/d/1sd41-3wF0cPki8Qm_PEIzlrhy3WPjWJC/view?usp=sharing"),
                W("8.1", '', "https://drive.google.com/file/d/1Wga_6_DTsDd9to9sG51d5sIo2I-lkU5J/view?usp=sharing"),
                W("9.2", '', "https://drive.google.com/file/d/1MDOB8jsWcvdERJwU1R5rUM16btbzrtiy/view?usp=sharing"),
                W("10", '', "https://drive.google.com/file/d/1wHw_AU0AnzGcFKN2KaFnCDU8wHJ_jYJG/view?usp=sharing"),
                W("11.1", '', "https://drive.google.com/file/d/1qRxg-WxJBqExIAAPXgXaBIBnf2qTkvf6/view?usp=sharing"),
                W("12.1", '', "https://drive.google.com/file/d/1aMuc21v9jUrn4dO4LjEmORk9NXIMp2Ur/view?usp=sharing"),
            ],
        },
        ("4course", "Языки написания спецификаций"): {
            "report": [
                W("1", "по созаднию диаграмм для ВКР", "https://github.com/m3smerized/UML"),
            ],
        },
    }

