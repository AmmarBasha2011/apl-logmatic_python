"""مولّد تلقائياً — مكتبة logmatic_python لـ APL.

مكتبة logmatic_python للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية logmatic، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LOGMATIC_PYTHON_FUNCS = {
    "لوجماتيك_جسون_فورماتير": "logmatic.JsonFormatter",
    "لوجماتيك_جسون_فورماتير_بروسيس_سجل_ريكورد": "logmatic.JsonFormatter.process_log_record",
    "لوجماتيك_سيس_سجل_جسون_هاندلير": "logmatic.SysLogJsonHandler",
    "لوجماتيك_سيس_سجل_جسون_هاندلير_فورمات": "logmatic.SysLogJsonHandler.format",
    "لوجماتيك_لوجماتيك_هاندلير": "logmatic.LogmaticHandler",
    "لوجماتيك_لوجماتيك_هاندلير_ماك_بيكل": "logmatic.LogmaticHandler.makePickle",
    "لوجماتيك_لوجماتيك_هاندلير_ماك_سوكيت": "logmatic.LogmaticHandler.makeSocket",
}

LOGMATIC_PYTHON_CONSTS = {
}

IMPORT_MODULES = ['logmatic']
IMPORT_CHECK = r"(?<![\w.])(?:logmatic)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LOGMATIC_PYTHON_HELP = [
    "# logmatic_python - مكتبة logmatic_python للغة APL",
]

_LOGMATIC_PYTHON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _logmatic_python_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LOGMATIC_PYTHON_CONSTS:
        return LOGMATIC_PYTHON_CONSTS[word]
    if word in LOGMATIC_PYTHON_FUNCS:
        return LOGMATIC_PYTHON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LOGMATIC_PYTHON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LOGMATIC_PYTHON_TOKEN.sub(_logmatic_python_replace, text)
