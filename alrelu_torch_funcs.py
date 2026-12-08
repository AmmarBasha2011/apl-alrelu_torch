"""مولّد تلقائياً — مكتبة alrelu_torch لـ APL.

مكتبة alrelu_torch للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية alrelu_torch، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ALRELU_TORCH_FUNCS = {
    "الريلو_تورتش_فونكتيونال_الريلو": "alrelu_torch.functional.alrelu",
    "الريلو_تورتش_مودوليس_AL_ري_LU": "alrelu_torch.modules.ALReLU",
    "الريلو_تورتش_مودوليس_AL_ري_LU_فوروارد": "alrelu_torch.modules.ALReLU.forward",
    "الريلو_تورتش_مودوليس_ترينابل_AL_ري_LU": "alrelu_torch.modules.TrainableALReLU",
    "الريلو_تورتش_مودوليس_ترينابل_AL_ري_LU_فوروارد": "alrelu_torch.modules.TrainableALReLU.forward",
    "الريلو_تورتش_مودوليس_ترينابل_AL_ري_LU_يفيكتيف_الفا": "alrelu_torch.modules.TrainableALReLU.effective_alpha",
}

ALRELU_TORCH_CONSTS = {
}

IMPORT_MODULES = ['alrelu_torch', 'alrelu_torch.functional', 'alrelu_torch.modules']
IMPORT_CHECK = r"(?<![\w.])(?:alrelu_torch)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ALRELU_TORCH_HELP = [
    "# alrelu_torch - مكتبة alrelu_torch للغة APL",
]

_ALRELU_TORCH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _alrelu_torch_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ALRELU_TORCH_CONSTS:
        return ALRELU_TORCH_CONSTS[word]
    if word in ALRELU_TORCH_FUNCS:
        return ALRELU_TORCH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ALRELU_TORCH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ALRELU_TORCH_TOKEN.sub(_alrelu_torch_replace, text)
