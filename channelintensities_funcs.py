"""مولّد تلقائياً — مكتبة channelintensities لـ APL.

مكتبة channelintensities للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية channelintensities، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CHANNELINTENSITIES_FUNCS = {
    "مكتبة_وتيل_بروب_وب_ويغت_مابس": "channelintensities.util.prop_up_weight_maps",
    "مكتبة_وتيل_حمّل_بيانات": "channelintensities.util.load_data",
    "مكتبة_وتيل_حمّل_جسون": "channelintensities.util.load_json",
    "مكتبة_وتيل_حمّل_ميتاداتا": "channelintensities.util.load_metadata",
    "مكتبة_وتيل_حمّل_ويغت_مابس": "channelintensities.util.load_weight_maps",
    "مكتبة_وتيل_ساف_جسون": "channelintensities.util.save_json",
    "مكتبة_وتيل_ساف_ريس_جسون": "channelintensities.util.save_res_json",
    "مكتبة_وتيل_ساف_نتيجة": "channelintensities.util.save_result",
    "مكتبة_وتيل_ساف_ويغت_مابس": "channelintensities.util.save_weight_maps",
    "مكتبة_وتيل_كروب_ويغت_مابس": "channelintensities.util.crop_weight_maps",
}

CHANNELINTENSITIES_CONSTS = {
}

IMPORT_MODULES = ['channelintensities', 'channelintensities.util']
IMPORT_CHECK = r"(?<![\w.])(?:channelintensities)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CHANNELINTENSITIES_HELP = [
    "# channelintensities - مكتبة channelintensities للغة APL",
]

_CHANNELINTENSITIES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _channelintensities_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CHANNELINTENSITIES_CONSTS:
        return CHANNELINTENSITIES_CONSTS[word]
    if word in CHANNELINTENSITIES_FUNCS:
        return CHANNELINTENSITIES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CHANNELINTENSITIES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CHANNELINTENSITIES_TOKEN.sub(_channelintensities_replace, text)
