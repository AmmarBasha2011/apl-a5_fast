"""مولّد تلقائياً — مكتبة a5_fast لـ APL.

مكتبة a5_fast للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية a5_fast، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

A5_FAST_FUNCS = {
    "ا_5_فاست_ا_5_فاست_جريد_ديسك": "a5_fast.a5_fast.grid_disk",
    "ا_5_فاست_ا_5_فاست_جلب_ريس_0_سيلس": "a5_fast.a5_fast.get_res0_cells",
    "ا_5_فاست_ا_5_فاست_جلب_ريسولوتيون": "a5_fast.a5_fast.get_resolution",
    "ا_5_فاست_ا_5_فاست_جلب_نوم_سيلس": "a5_fast.a5_fast.get_num_cells",
    "ا_5_فاست_ا_5_فاست_سيل_إلى_بارينت": "a5_fast.a5_fast.cell_to_parent",
    "ا_5_فاست_ا_5_فاست_سيل_إلى_باونداري": "a5_fast.a5_fast.cell_to_boundary",
    "ا_5_فاست_ا_5_فاست_سيل_إلى_تشيلدرين": "a5_fast.a5_fast.cell_to_children",
    "ا_5_فاست_ا_5_فاست_سيل_إلى_لونلات": "a5_fast.a5_fast.cell_to_lonlat",
    "ا_5_فاست_ا_5_فاست_سيل_اري": "a5_fast.a5_fast.cell_area",
    "ا_5_فاست_ا_5_فاست_كومباكت": "a5_fast.a5_fast.compact",
    "ا_5_فاست_ا_5_فاست_لونلات_إلى_سيل": "a5_fast.a5_fast.lonlat_to_cell",
    "ا_5_فاست_ا_5_فاست_لونلات_إلى_سيل_باتش": "a5_fast.a5_fast.lonlat_to_cell_batch",
    "ا_5_فاست_ا_5_فاست_هيكس_إلى_و_64": "a5_fast.a5_fast.hex_to_u64",
    "ا_5_فاست_ا_5_فاست_و_64_إلى_هيكس": "a5_fast.a5_fast.u64_to_hex",
    "ا_5_فاست_ا_5_فاست_ونكومباكت": "a5_fast.a5_fast.uncompact",
}

A5_FAST_CONSTS = {
}

IMPORT_MODULES = ['a5_fast', 'a5_fast.a5_fast']
IMPORT_CHECK = r"(?<![\w.])(?:a5_fast)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

A5_FAST_HELP = [
    "# a5_fast - مكتبة a5_fast للغة APL",
]

_A5_FAST_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _a5_fast_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in A5_FAST_CONSTS:
        return A5_FAST_CONSTS[word]
    if word in A5_FAST_FUNCS:
        return A5_FAST_FUNCS[word] + (open_paren or "")
    return match.group(0)


def A5_FAST_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _A5_FAST_TOKEN.sub(_a5_fast_replace, text)
