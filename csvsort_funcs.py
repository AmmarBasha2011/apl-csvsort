"""مولّد تلقائياً — مكتبة csvsort لـ APL.

مكتبة csvsort للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية csvsort، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CSVSORT_FUNCS = {
    "كسفسورت_بارس_كولومنس": "csvsort.parse_columns",
    "كسفسورت_جلب_مفتاح": "csvsort.get_key",
    "كسفسورت_ديكوراتيد_كسف": "csvsort.decorated_csv",
    "كسفسورت_كسف_رتّب_خطأ": "csvsort.CsvSortError",
    "كسفسورت_كسفسبليت": "csvsort.csvsplit",
    "كسفسورت_كسفسورت": "csvsort.csvsort",
    "كسفسورت_ميرجيسورت": "csvsort.mergesort",
    "كسفسورت_ميموريسورت": "csvsort.memorysort",
    "كسفسورت_مين": "csvsort.main",
}

CSVSORT_CONSTS = {
}

IMPORT_MODULES = ['csvsort']
IMPORT_CHECK = r"(?<![\w.])(?:csvsort)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CSVSORT_HELP = [
    "# csvsort - مكتبة csvsort للغة APL",
]

_CSVSORT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _csvsort_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CSVSORT_CONSTS:
        return CSVSORT_CONSTS[word]
    if word in CSVSORT_FUNCS:
        return CSVSORT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CSVSORT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CSVSORT_TOKEN.sub(_csvsort_replace, text)
