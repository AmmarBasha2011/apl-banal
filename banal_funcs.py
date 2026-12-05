"""مولّد تلقائياً — مكتبة banal لـ APL.

مكتبة banal للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية banal، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BANAL_FUNCS = {
    "بانال_بولس_اس_منطقي": "banal.bools.as_bool",
    "بانال_ديكتس_كلين_قاموس": "banal.dicts.clean_dict",
    "بانال_ديكتس_مفاتيح_قيم": "banal.dicts.keys_values",
    "بانال_ديكتس_هل_مابينج": "banal.dicts.is_mapping",
    "بانال_ديكتس_ينسور_قاموس": "banal.dicts.ensure_dict",
    "بانال_ذاكرة_مؤقتة_بايتات_تكرار": "banal.cache.bytes_iter",
    "بانال_ذاكرة_مؤقتة_هاش_بيانات": "banal.cache.hash_data",
    "بانال_فيليسيستيم_ديكود_مسار": "banal.filesystem.decode_path",
    "بانال_ليستس_أول": "banal.lists.first",
    "بانال_ليستس_فريد_قائمة": "banal.lists.unique_list",
    "بانال_ليستس_مقطّع_تكرار": "banal.lists.chunked_iter",
    "بانال_ليستس_مقطّع_تكرار_سيتس": "banal.lists.chunked_iter_sets",
    "بانال_ليستس_هل_تسلسل": "banal.lists.is_sequence",
    "بانال_ليستس_هل_ليستيش": "banal.lists.is_listish",
    "بانال_ليستس_ينسور_قائمة": "banal.lists.ensure_list",
}

BANAL_CONSTS = {
    "بانال_ذاكرة_مؤقتة_HASH_ينكودينج": "banal.cache.HASH_ENCODING",
}

IMPORT_MODULES = ['banal', 'banal.bools', 'banal.cache', 'banal.dicts', 'banal.filesystem', 'banal.lists']
IMPORT_CHECK = r"(?<![\w.])(?:banal)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BANAL_HELP = [
    "# banal - مكتبة banal للغة APL",
]

_BANAL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _banal_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BANAL_CONSTS:
        return BANAL_CONSTS[word]
    if word in BANAL_FUNCS:
        return BANAL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BANAL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BANAL_TOKEN.sub(_banal_replace, text)
