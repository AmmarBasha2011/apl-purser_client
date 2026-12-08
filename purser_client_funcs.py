"""مولّد تلقائياً — مكتبة purser_client لـ APL.

مكتبة purser_client للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية purser_client، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PURSER_CLIENT_FUNCS = {
    "بورسير_كلينت_بورسير": "purser_client.Purser",
    "بورسير_كلينت_بورسير_بروبوس_بيمينت": "purser_client.Purser.propose_payment",
    "بورسير_كلينت_بورسير_جلب_بانك_ملف": "purser_client.Purser.get_bank_file",
    "بورسير_كلينت_بورسير_جلب_بروبوسال": "purser_client.Purser.get_proposal",
    "بورسير_كلينت_بورسير_جلب_بيمينت_دوسير": "purser_client.Purser.get_payment_dossier",
    "بورسير_كلينت_بورسير_جلب_ينفويك": "purser_client.Purser.get_invoice",
    "بورسير_كلينت_بورسير_خطأ": "purser_client.PurserError",
    "بورسير_كلينت_بورسير_شغّل_شادو_نمط": "purser_client.Purser.run_shadow_mode",
    "بورسير_كلينت_بورسير_فروم_ينف": "purser_client.Purser.from_env",
    "بورسير_كلينت_بورسير_قائمة_بيابل_ينفويسيس": "purser_client.Purser.list_payable_invoices",
    "بورسير_كلينت_بورسير_قائمة_ينفويسيس": "purser_client.Purser.list_invoices",
    "بورسير_كلينت_بورسير_مي": "purser_client.Purser.me",
    "بورسير_كلينت_بورسير_ينفويسيس": "purser_client.Purser.invoices",
}

PURSER_CLIENT_CONSTS = {
}

IMPORT_MODULES = ['purser_client']
IMPORT_CHECK = r"(?<![\w.])(?:purser_client)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PURSER_CLIENT_HELP = [
    "# purser_client - مكتبة purser_client للغة APL",
]

_PURSER_CLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _purser_client_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PURSER_CLIENT_CONSTS:
        return PURSER_CLIENT_CONSTS[word]
    if word in PURSER_CLIENT_FUNCS:
        return PURSER_CLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PURSER_CLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PURSER_CLIENT_TOKEN.sub(_purser_client_replace, text)
