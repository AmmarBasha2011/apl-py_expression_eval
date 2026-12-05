"""مولّد تلقائياً — مكتبة py_expression_eval لـ APL.

مكتبة py_expression_eval للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية py_expression_eval، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PY_EXPRESSION_EVAL_FUNCS = {
    "بي_يكسبريسيون_يفال_بارسير": "py_expression_eval.Parser",
    "بي_يكسبريسيون_يفال_بارسير_أضف": "py_expression_eval.Parser.add",
    "بي_يكسبريسيون_يفال_بارسير_ألحق": "py_expression_eval.Parser.append",
    "بي_يكسبريسيون_يفال_بارسير_اتاند": "py_expression_eval.Parser.atand",
    "بي_يكسبريسيون_يفال_بارسير_ادفونك": "py_expression_eval.Parser.addfunc",
    "بي_يكسبريسيون_يفال_بارسير_اسيند": "py_expression_eval.Parser.asind",
    "بي_يكسبريسيون_يفال_بارسير_اكوسد": "py_expression_eval.Parser.acosd",
    "بي_يكسبريسيون_يفال_بارسير_اند_وبيراتور": "py_expression_eval.Parser.andOperator",
    "بي_يكسبريسيون_يفال_بارسير_بارس": "py_expression_eval.Parser.parse",
    "بي_يكسبريسيون_يفال_بارسير_بو": "py_expression_eval.Parser.pow",
    "بي_يكسبريسيون_يفال_بارسير_بيت": "py_expression_eval.Parser.pyt",
    "بي_يكسبريسيون_يفال_بارسير_تاند": "py_expression_eval.Parser.tand",
    "بي_يكسبريسيون_يفال_بارسير_جريتير_ثان": "py_expression_eval.Parser.greaterThan",
    "بي_يكسبريسيون_يفال_بارسير_جريتير_ثان_يكوال": "py_expression_eval.Parser.greaterThanEqual",
    "بي_يكسبريسيون_يفال_بارسير_خطأ_بارسينج": "py_expression_eval.Parser.error_parsing",
    "بي_يكسبريسيون_يفال_بارسير_ديف": "py_expression_eval.Parser.div",
    "بي_يكسبريسيون_يفال_بارسير_رول": "py_expression_eval.Parser.roll",
    "بي_يكسبريسيون_يفال_بارسير_سوب": "py_expression_eval.Parser.sub",
    "بي_يكسبريسيون_يفال_بارسير_سيند": "py_expression_eval.Parser.sind",
    "بي_يكسبريسيون_يفال_بارسير_عشوائي": "py_expression_eval.Parser.random",
    "بي_يكسبريسيون_يفال_بارسير_فاك": "py_expression_eval.Parser.fac",
    "بي_يكسبريسيون_يفال_بارسير_كسور_وبيراتور": "py_expression_eval.Parser.xorOperator",
    "بي_يكسبريسيون_يفال_بارسير_كوسد": "py_expression_eval.Parser.cosd",
    "بي_يكسبريسيون_يفال_بارسير_كونكات": "py_expression_eval.Parser.concat",
    "بي_يكسبريسيون_يفال_بارسير_ليس_ثان": "py_expression_eval.Parser.lessThan",
    "بي_يكسبريسيون_يفال_بارسير_ليس_ثان_يكوال": "py_expression_eval.Parser.lessThanEqual",
    "بي_يكسبريسيون_يفال_بارسير_مود": "py_expression_eval.Parser.mod",
    "بي_يكسبريسيون_يفال_بارسير_مول": "py_expression_eval.Parser.mul",
    "بي_يكسبريسيون_يفال_بارسير_نوت_وبيراتور": "py_expression_eval.Parser.notOperator",
    "بي_يكسبريسيون_يفال_بارسير_نوت_يكوال": "py_expression_eval.Parser.notEqual",
    "بي_يكسبريسيون_يفال_بارسير_نيج": "py_expression_eval.Parser.neg",
    "بي_يكسبريسيون_يفال_بارسير_هل_بوسيتيف_سيجن": "py_expression_eval.Parser.isPositiveSign",
    "بي_يكسبريسيون_يفال_بارسير_هل_رقم": "py_expression_eval.Parser.isNumber",
    "بي_يكسبريسيون_يفال_بارسير_هل_سيجن": "py_expression_eval.Parser.isSign",
    "بي_يكسبريسيون_يفال_بارسير_هل_فار": "py_expression_eval.Parser.isVar",
    "بي_يكسبريسيون_يفال_بارسير_هل_فاصلة": "py_expression_eval.Parser.isComma",
    "بي_يكسبريسيون_يفال_بارسير_هل_كومينت": "py_expression_eval.Parser.isComment",
    "بي_يكسبريسيون_يفال_بارسير_هل_كونست": "py_expression_eval.Parser.isConst",
    "بي_يكسبريسيون_يفال_بارسير_هل_لوجيكال_نوت": "py_expression_eval.Parser.isLogicalNot",
    "بي_يكسبريسيون_يفال_بارسير_هل_نص": "py_expression_eval.Parser.isString",
    "بي_يكسبريسيون_يفال_بارسير_هل_نيجاتيف_سيجن": "py_expression_eval.Parser.isNegativeSign",
    "بي_يكسبريسيون_يفال_بارسير_هل_وب_1": "py_expression_eval.Parser.isOp1",
    "بي_يكسبريسيون_يفال_بارسير_هل_وب_2": "py_expression_eval.Parser.isOp2",
    "بي_يكسبريسيون_يفال_بارسير_هل_وبيراتور": "py_expression_eval.Parser.isOperator",
    "بي_يكسبريسيون_يفال_بارسير_هل_وهيت": "py_expression_eval.Parser.isWhite",
    "بي_يكسبريسيون_يفال_بارسير_هل_يسار_بارينث": "py_expression_eval.Parser.isLeftParenth",
    "بي_يكسبريسيون_يفال_بارسير_هل_يمين_بارينث": "py_expression_eval.Parser.isRightParenth",
    "بي_يكسبريسيون_يفال_بارسير_ور_وبيراتور": "py_expression_eval.Parser.orOperator",
    "بي_يكسبريسيون_يفال_بارسير_ونيسكاب": "py_expression_eval.Parser.unescape",
    "بي_يكسبريسيون_يفال_بارسير_يف_فونكتيون": "py_expression_eval.Parser.ifFunction",
    "بي_يكسبريسيون_يفال_بارسير_يفالوات": "py_expression_eval.Parser.evaluate",
    "بي_يكسبريسيون_يفال_بارسير_يكوال": "py_expression_eval.Parser.equal",
    "بي_يكسبريسيون_يفال_بارسير_ين_وبيراتور": "py_expression_eval.Parser.inOperator",
    "بي_يكسبريسيون_يفال_توكين": "py_expression_eval.Token",
    "بي_يكسبريسيون_يفال_توكين_إلى_نص": "py_expression_eval.Token.toString",
    "بي_يكسبريسيون_يفال_يكسبريسيون": "py_expression_eval.Expression",
    "بي_يكسبريسيون_يفال_يكسبريسيون_إلى_نص": "py_expression_eval.Expression.toString",
    "بي_يكسبريسيون_يفال_يكسبريسيون_سوبستيتوت": "py_expression_eval.Expression.substitute",
    "بي_يكسبريسيون_يفال_يكسبريسيون_سيمبليفي": "py_expression_eval.Expression.simplify",
    "بي_يكسبريسيون_يفال_يكسبريسيون_سيمبولس": "py_expression_eval.Expression.symbols",
    "بي_يكسبريسيون_يفال_يكسبريسيون_فاريابليس": "py_expression_eval.Expression.variables",
    "بي_يكسبريسيون_يفال_يكسبريسيون_يفالوات": "py_expression_eval.Expression.evaluate",
}

PY_EXPRESSION_EVAL_CONSTS = {
    "بي_يكسبريسيون_يفال_TOP1": "py_expression_eval.TOP1",
    "بي_يكسبريسيون_يفال_TOP2": "py_expression_eval.TOP2",
    "بي_يكسبريسيون_يفال_TVAR": "py_expression_eval.TVAR",
    "بي_يكسبريسيون_يفال_بارسير_CALL": "py_expression_eval.Parser.CALL",
    "بي_يكسبريسيون_يفال_بارسير_COMMA": "py_expression_eval.Parser.COMMA",
    "بي_يكسبريسيون_يفال_بارسير_SIGN": "py_expression_eval.Parser.SIGN",
    "بي_يكسبريسيون_يفال_بارسير_بريماري": "py_expression_eval.Parser.PRIMARY",
    "بي_يكسبريسيون_يفال_بارسير_ربارين": "py_expression_eval.Parser.RPAREN",
    "بي_يكسبريسيون_يفال_بارسير_فونكتيون": "py_expression_eval.Parser.FUNCTION",
    "بي_يكسبريسيون_يفال_بارسير_لبارين": "py_expression_eval.Parser.LPAREN",
    "بي_يكسبريسيون_يفال_بارسير_نولاري_CALL": "py_expression_eval.Parser.NULLARY_CALL",
    "بي_يكسبريسيون_يفال_بارسير_وبيراتور": "py_expression_eval.Parser.OPERATOR",
    "بي_يكسبريسيون_يفال_تفونكال": "py_expression_eval.TFUNCALL",
    "بي_يكسبريسيون_يفال_تنومبير": "py_expression_eval.TNUMBER",
}

IMPORT_MODULES = ['py_expression_eval']
IMPORT_CHECK = r"(?<![\w.])(?:py_expression_eval)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PY_EXPRESSION_EVAL_HELP = [
    "# py_expression_eval - مكتبة py_expression_eval للغة APL",
]

_PY_EXPRESSION_EVAL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _py_expression_eval_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PY_EXPRESSION_EVAL_CONSTS:
        return PY_EXPRESSION_EVAL_CONSTS[word]
    if word in PY_EXPRESSION_EVAL_FUNCS:
        return PY_EXPRESSION_EVAL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PY_EXPRESSION_EVAL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PY_EXPRESSION_EVAL_TOKEN.sub(_py_expression_eval_replace, text)
