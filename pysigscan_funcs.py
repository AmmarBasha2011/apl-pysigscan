"""مولّد تلقائياً — مكتبة pysigscan لـ APL.

مكتبة pysigscan للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pysigscan، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYSIGSCAN_FUNCS = {
    "باي_سيج_سكان_جلب_فيرسيون": "pysigscan.get_version",
    "باي_سيج_سكان_سكان_حالة": "pysigscan.scan_state",
    "باي_سيج_سكان_سكان_حالة_جلب_رقم_من_سكان_ريسولتس": "pysigscan.scan_state.get_number_of_scan_results",
    "باي_سيج_سكان_سكان_حالة_جلب_سكان_نتيجة": "pysigscan.scan_state.get_scan_result",
    "باي_سيج_سكان_سكان_حالة_ضبط_بيانات_حجم": "pysigscan.scan_state.set_data_size",
    "باي_سيج_سكان_سكان_ريسولتس": "pysigscan.scan_results",
    "باي_سيج_سكان_سكان_نتيجة": "pysigscan.scan_result",
    "باي_سيج_سكان_سكان_نتيجة_جلب_يدينتيفير": "pysigscan.scan_result.get_identifier",
    "باي_سيج_سكان_سكانير": "pysigscan.scanner",
    "باي_سيج_سكان_سكانير_أضف_سيجناتور": "pysigscan.scanner.add_signature",
    "باي_سيج_سكان_سكانير_سكان_إيقاف": "pysigscan.scanner.scan_stop",
    "باي_سيج_سكان_سكانير_سكان_بدء": "pysigscan.scanner.scan_start",
    "باي_سيج_سكان_سكانير_سكان_بوفير": "pysigscan.scanner.scan_buffer",
    "باي_سيج_سكان_سكانير_سكان_ملف": "pysigscan.scanner.scan_file",
    "باي_سيج_سكان_سكانير_سكان_ملف_وبجيكت": "pysigscan.scanner.scan_file_object",
    "باي_سيج_سكان_سكانير_سيجنال_ابورت": "pysigscan.scanner.signal_abort",
    "باي_سيج_سكان_سكانير_ضبط_سكان_بوفير_حجم": "pysigscan.scanner.set_scan_buffer_size",
    "باي_سيج_سكان_سيجناتور_أعلام": "pysigscan.signature_flags",
}

PYSIGSCAN_CONSTS = {
    "باي_سيج_سكان_سيجناتور_أعلام_NO_وفسيت": "pysigscan.signature_flags.NO_OFFSET",
    "باي_سيج_سكان_سيجناتور_أعلام_ريلاتيف_FROM_END": "pysigscan.signature_flags.RELATIVE_FROM_END",
    "باي_سيج_سكان_سيجناتور_أعلام_ريلاتيف_FROM_START": "pysigscan.signature_flags.RELATIVE_FROM_START",
    "باي_سيج_سكان_سيجناتور_أعلام_وفسيت_ريلاتيف_FROM_END": "pysigscan.signature_flags.OFFSET_RELATIVE_FROM_END",
    "باي_سيج_سكان_سيجناتور_أعلام_وفسيت_ريلاتيف_FROM_START": "pysigscan.signature_flags.OFFSET_RELATIVE_FROM_START",
}

IMPORT_MODULES = ['pysigscan']
IMPORT_CHECK = r"(?<![\w.])(?:pysigscan)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYSIGSCAN_HELP = [
    "# pysigscan - مكتبة pysigscan للغة APL",
]

_PYSIGSCAN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pysigscan_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYSIGSCAN_CONSTS:
        return PYSIGSCAN_CONSTS[word]
    if word in PYSIGSCAN_FUNCS:
        return PYSIGSCAN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYSIGSCAN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYSIGSCAN_TOKEN.sub(_pysigscan_replace, text)
