"""مولّد تلقائياً — مكتبة pywinding لـ APL.

مكتبة pywinding للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pywinding، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYWINDING_FUNCS = {
    "بيويندينج_تيستبينتشيس_تيستبينتش_B_سويب": "pywinding.Testbenches.Testbench_B_Sweep",
    "بيويندينج_تيستبينتشيس_تيستبينتش_B_سويب_برينت_ريسولتس": "pywinding.Testbenches.Testbench_B_Sweep.print_results",
    "بيويندينج_تيستبينتشيس_تيستبينتش_B_سويب_بلوت_ريسولتس": "pywinding.Testbenches.Testbench_B_Sweep.plot_results",
    "بيويندينج_تيستبينتشيس_تيستبينتش_B_سويب_ساف_ريسولتس": "pywinding.Testbenches.Testbench_B_Sweep.save_results",
    "بيويندينج_تيستبينتشيس_تيستبينتش_B_سويب_سيمولات": "pywinding.Testbenches.Testbench_B_Sweep.simulate",
    "بيويندينج_تيستبينتشيس_شغّل": "pywinding.Testbenches.run",
    "بيويندينج_وتيليتي_تيمير": "pywinding.Utility.Timer",
    "بيويندينج_وتيليتي_كلينوب": "pywinding.Utility.cleanup",
}

PYWINDING_CONSTS = {
}

IMPORT_MODULES = ['pywinding', 'pywinding.Coil', 'pywinding.Helmholtz', 'pywinding.Magneto.Magneto', 'pywinding.Testbenches', 'pywinding.Utility']
IMPORT_CHECK = r"(?<![\w.])(?:pywinding)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYWINDING_HELP = [
    "# pywinding - مكتبة pywinding للغة APL",
]

_PYWINDING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pywinding_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYWINDING_CONSTS:
        return PYWINDING_CONSTS[word]
    if word in PYWINDING_FUNCS:
        return PYWINDING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYWINDING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYWINDING_TOKEN.sub(_pywinding_replace, text)
