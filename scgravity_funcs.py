"""مولّد تلقائياً — مكتبة scgravity لـ APL.

مكتبة scgravity للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية scgravity، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SCGRAVITY_FUNCS = {
    "سكجرافيتي_إنشاء_ق_بين": "scgravity.create_q_bin",
    "سكجرافيتي_جلب_مفاتيح_ويث_ثانية_مفتاح": "scgravity.get_keys_with_second_key",
    "سكجرافيتي_صفّي_بيانات": "scgravity.filter_data",
    "سكجرافيتي_كال_بينديكس": "scgravity.cal_bindex",
    "سكجرافيتي_كال_ريل_ينفير_مجموع": "scgravity.cal_real_infer_sum",
    "سكجرافيتي_كالكولات_سومس": "scgravity.calculate_sums",
    "سكجرافيتي_كالكولات_ماس": "scgravity.calculate_mass",
}

SCGRAVITY_CONSTS = {
}

IMPORT_MODULES = ['scgravity']
IMPORT_CHECK = r"(?<![\w.])(?:scgravity)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SCGRAVITY_HELP = [
    "# scgravity - مكتبة scgravity للغة APL",
]

_SCGRAVITY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _scgravity_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SCGRAVITY_CONSTS:
        return SCGRAVITY_CONSTS[word]
    if word in SCGRAVITY_FUNCS:
        return SCGRAVITY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SCGRAVITY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SCGRAVITY_TOKEN.sub(_scgravity_replace, text)
