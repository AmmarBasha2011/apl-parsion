"""مولّد تلقائياً — مكتبة parsion لـ APL.

مكتبة parsion للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية parsion، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PARSION_FUNCS = {
    "بارسيون_بارسيجين_بارسيون_FSM": "parsion.parsegen.ParsionFSM",
    "بارسيون_بارسيجين_بارسيون_FSM_جرامار_رول": "parsion.parsegen.ParsionFSMGrammarRule",
    "بارسيون_بارسيجين_بارسيون_FSM_جرامار_رول_جلب": "parsion.parsegen.ParsionFSMGrammarRule.get",
    "بارسيون_بارسيجين_بارسيون_FSM_جرامار_رول_يكسبورت": "parsion.parsegen.ParsionFSMGrammarRule.export",
    "بارسيون_بارسيجين_بارسيون_FSM_حالة": "parsion.parsegen.ParsionFSMState",
    "بارسيون_بارسيجين_بارسيون_FSM_حالة_التالي_سيمس": "parsion.parsegen.ParsionFSMState.next_syms",
    "بارسيون_بارسيجين_بارسيون_FSM_حالة_خذ": "parsion.parsegen.ParsionFSMState.take",
    "بارسيون_بارسيجين_بارسيون_FSM_حالة_ريدوكتيونس": "parsion.parsegen.ParsionFSMState.reductions",
    "بارسيون_بارسيجين_بارسيون_FSM_عنصر": "parsion.parsegen.ParsionFSMItem",
    "بارسيون_بارسيجين_بارسيون_FSM_عنصر_جلب_التالي": "parsion.parsegen.ParsionFSMItem.get_next",
    "بارسيون_بارسيجين_بارسيون_FSM_عنصر_خذ": "parsion.parsegen.ParsionFSMItem.take",
    "بارسيون_بارسيجين_بارسيون_FSM_عنصر_ميرج": "parsion.parsegen.ParsionFSMItem.merge",
    "بارسيون_بارسيجين_بارسيون_FSM_عنصر_هل_كومبليت": "parsion.parsegen.ParsionFSMItem.is_complete",
    "بارسيون_بارسيجين_بارسيون_FSM_عنصر_هل_ميرجابل": "parsion.parsegen.ParsionFSMItem.is_mergable",
    "بارسيون_بارسيجين_بارسيون_FSM_ميرج_خطأ": "parsion.parsegen.ParsionFSMMergeError",
    "بارسيون_بارسيجين_بارسيون_FSM_يكسبورت": "parsion.parsegen.ParsionFSM.export",
    "بارسيون_بارسير_بارسيون_بارسير": "parsion.parser.ParsionParser",
    "بارسيون_بارسير_بارسيون_بارسير_بارس": "parsion.parser.ParsionParser.parse",
    "بارسيون_بارسير_بارسيون_ستاك_عنصر": "parsion.parser.ParsionStackItem",
    "بارسيون_بارسير_بارسيون_كويوي_عنصر": "parsion.parser.ParsionQueueItem",
    "بارسيون_سيلف_تشيك_شغّل_سيلف_تشيك": "parsion.self_check.run_self_check",
    "بارسيون_كور_بارسيون": "parsion.core.Parsion",
    "بارسيون_كور_بارسيون_أساس": "parsion.core.ParsionBase",
    "بارسيون_كور_بارسيون_أساس_افتراضي_خطأ": "parsion.core.ParsionBase.default_error",
    "بارسيون_كور_بارسيون_أساس_بارس": "parsion.core.ParsionBase.parse",
    "بارسيون_كور_بارسيون_أساس_ينتري": "parsion.core.ParsionBase.entry",
    "بارسيون_كور_بارسيون_ستاتيك": "parsion.core.ParsionStatic",
    "بارسيون_ليكس_بارسيون_توكين": "parsion.lex.ParsionToken",
    "بارسيون_ليكس_بارسيون_ليكسير": "parsion.lex.ParsionLexer",
    "بارسيون_ليكس_بارسيون_ليكسير_التالي_توكين": "parsion.lex.ParsionLexer.next_token",
    "بارسيون_ليكس_بارسيون_ليكسير_توكينيز": "parsion.lex.ParsionLexer.tokenize",
    "بارسيون_ليكس_بارسيون_ليكسير_جلب_توكين_ضبط": "parsion.lex.ParsionLexer.get_token_set",
    "بارسيون_ليكس_بارسيون_ليكسير_خطأ": "parsion.lex.ParsionLexerError",
    "بارسيون_ليكس_بارسيون_نهاية_توكين": "parsion.lex.ParsionEndToken",
    "بارسيون_يكسيبتيونس_بارسيون_استثناء": "parsion.exceptions.ParsionException",
    "بارسيون_يكسيبتيونس_بارسيون_بارس_خطأ": "parsion.exceptions.ParsionParseError",
    "بارسيون_يكسيبتيونس_بارسيون_جينيراتور_خطأ": "parsion.exceptions.ParsionGeneratorError",
    "بارسيون_يكسيبتيونس_بارسيون_سيلف_تشيك_خطأ": "parsion.exceptions.ParsionSelfCheckError",
    "بارسيون_يكسيبتيونس_بارسيون_ينتيرنال_خطأ": "parsion.exceptions.ParsionInternalError",
}

PARSION_CONSTS = {
    "بارسيون_كور_بارسيون_أساس_SELF_CHECK": "parsion.core.ParsionBase.SELF_CHECK",
}

IMPORT_MODULES = ['parsion', 'parsion.core', 'parsion.exceptions', 'parsion.lex', 'parsion.parsegen', 'parsion.parser', 'parsion.self_check']
IMPORT_CHECK = r"(?<![\w.])(?:parsion)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PARSION_HELP = [
    "# parsion - مكتبة parsion للغة APL",
]

_PARSION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _parsion_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PARSION_CONSTS:
        return PARSION_CONSTS[word]
    if word in PARSION_FUNCS:
        return PARSION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PARSION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PARSION_TOKEN.sub(_parsion_replace, text)
