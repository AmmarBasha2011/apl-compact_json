"""مولّد تلقائياً — مكتبة compact_json لـ APL.

مكتبة compact_json للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية compact_json، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COMPACT_JSON_FUNCS = {
    "كومباكت_جسون_فورماتير_جسون_قيمة_كيند": "compact_json.formatter.JsonValueKind",
    "كومباكت_جسون_فورماتير_فورمات": "compact_json.formatter.Format",
    "كومباكت_جسون_فورماتير_فورماتيد_نود": "compact_json.formatter.FormattedNode",
    "كومباكت_جسون_فورماتير_فورماتيد_نود_كلينوب": "compact_json.formatter.FormattedNode.cleanup",
    "كومباكت_جسون_فورماتير_فورماتير": "compact_json.formatter.Formatter",
    "كومباكت_جسون_فورماتير_فورماتير_جلب_بروبيرتي_إحصاءات": "compact_json.formatter.Formatter.get_property_stats",
    "كومباكت_جسون_فورماتير_فورماتير_جلب_قائمة_إحصاءات": "compact_json.formatter.Formatter.get_list_stats",
    "كومباكت_جسون_فورماتير_فورماتير_جوستيفي_باراليل_أرقام": "compact_json.formatter.Formatter.justify_parallel_numbers",
    "كومباكت_جسون_فورماتير_فورماتير_سيرياليز": "compact_json.formatter.Formatter.serialize",
    "كومباكت_جسون_فورماتير_فورماتير_فرّغ": "compact_json.formatter.Formatter.dump",
    "كومباكت_جسون_فورماتير_فورماتير_فورمات_تابل_قائمة_قائمة": "compact_json.formatter.Formatter.format_table_list_list",
    "كومباكت_جسون_فورماتير_فورماتير_فورمات_تابل_قائمة_قاموس": "compact_json.formatter.Formatter.format_table_list_dict",
    "كومباكت_جسون_فورماتير_فورماتير_فورمات_تابل_قاموس_قائمة": "compact_json.formatter.Formatter.format_table_dict_list",
    "كومباكت_جسون_فورماتير_فورماتير_فورمات_تابل_قاموس_قاموس": "compact_json.formatter.Formatter.format_table_dict_dict",
    "كومباكت_جسون_فورماتير_فورماتير_فورمات_سيمبل": "compact_json.formatter.Formatter.format_simple",
    "كومباكت_جسون_فورماتير_فورماتير_فورمات_قائمة": "compact_json.formatter.Formatter.format_list",
    "كومباكت_جسون_فورماتير_فورماتير_فورمات_قائمة_تابل_رو": "compact_json.formatter.Formatter.format_list_table_row",
    "كومباكت_جسون_فورماتير_فورماتير_فورمات_قائمة_مولتيلين_كومباكت": "compact_json.formatter.Formatter.format_list_multiline_compact",
    "كومباكت_جسون_فورماتير_فورماتير_فورمات_قائمة_يكسبانديد": "compact_json.formatter.Formatter.format_list_expanded",
    "كومباكت_جسون_فورماتير_فورماتير_فورمات_قائمة_ينلين": "compact_json.formatter.Formatter.format_list_inline",
    "كومباكت_جسون_فورماتير_فورماتير_فورمات_قاموس": "compact_json.formatter.Formatter.format_dict",
    "كومباكت_جسون_فورماتير_فورماتير_فورمات_قاموس_تابل_رو": "compact_json.formatter.Formatter.format_dict_table_row",
    "كومباكت_جسون_فورماتير_فورماتير_فورمات_قاموس_مولتيلين_كومباكت": "compact_json.formatter.Formatter.format_dict_multiline_compact",
    "كومباكت_جسون_فورماتير_فورماتير_فورمات_قاموس_يكسبانديد": "compact_json.formatter.Formatter.format_dict_expanded",
    "كومباكت_جسون_فورماتير_فورماتير_فورمات_قاموس_ينلين": "compact_json.formatter.Formatter.format_dict_inline",
    "كومباكت_جسون_فورماتير_فورماتير_فورمات_يليمينت": "compact_json.formatter.Formatter.format_element",
    "كومباكت_جسون_فورماتير_فورماتير_كومبين": "compact_json.formatter.Formatter.combine",
    "كومباكت_جسون_فورماتير_فورماتير_نص_طول": "compact_json.formatter.Formatter.str_len",
    "كومباكت_جسون_فورماتير_فورماتير_يمبتي_قائمة": "compact_json.formatter.Formatter.empty_list",
    "كومباكت_جسون_فورماتير_فورماتير_يمبتي_قاموس": "compact_json.formatter.Formatter.empty_dict",
    "كومباكت_جسون_فورماتير_فورماتير_يندينت": "compact_json.formatter.Formatter.indent",
    "كومباكت_جسون_فورماتير_فورماتير_ينيت_ينتيرنالس": "compact_json.formatter.Formatter.init_internals",
    "كومباكت_جسون_فورماتير_كولومن_إحصاءات": "compact_json.formatter.ColumnStats",
    "كومباكت_جسون_فورماتير_كولومن_إحصاءات_حدّث": "compact_json.formatter.ColumnStats.update",
    "كومباكت_جسون_فورماتير_كولومن_إحصاءات_فورمات_قيمة": "compact_json.formatter.ColumnStats.format_value",
    "كومباكت_جسون_فورماتير_يول_ستيل": "compact_json.formatter.EolStyle",
}

COMPACT_JSON_CONSTS = {
    "كومباكت_جسون_فورماتير_TYPE_تشيكينج": "compact_json.formatter.TYPE_CHECKING",
    "كومباكت_جسون_فورماتير_جسون_قيمة_كيند_DICT": "compact_json.formatter.JsonValueKind.DICT",
    "كومباكت_جسون_فورماتير_جسون_قيمة_كيند_FLOAT": "compact_json.formatter.JsonValueKind.FLOAT",
    "كومباكت_جسون_فورماتير_جسون_قيمة_كيند_INT": "compact_json.formatter.JsonValueKind.INT",
    "كومباكت_جسون_فورماتير_جسون_قيمة_كيند_LIST": "compact_json.formatter.JsonValueKind.LIST",
    "كومباكت_جسون_فورماتير_جسون_قيمة_كيند_NULL": "compact_json.formatter.JsonValueKind.NULL",
    "كومباكت_جسون_فورماتير_جسون_قيمة_كيند_بولين": "compact_json.formatter.JsonValueKind.BOOLEAN",
    "كومباكت_جسون_فورماتير_جسون_قيمة_كيند_نص": "compact_json.formatter.JsonValueKind.STRING",
    "كومباكت_جسون_فورماتير_جسون_قيمة_كيند_ونديفينيد": "compact_json.formatter.JsonValueKind.UNDEFINED",
    "كومباكت_جسون_فورماتير_فورمات_مولتيلين_كومباكت": "compact_json.formatter.Format.MULTILINE_COMPACT",
    "كومباكت_جسون_فورماتير_فورمات_يكسبانديد": "compact_json.formatter.Format.EXPANDED",
    "كومباكت_جسون_فورماتير_فورمات_ينلين": "compact_json.formatter.Format.INLINE",
    "كومباكت_جسون_فورماتير_فورمات_ينلين_تابولار": "compact_json.formatter.Format.INLINE_TABULAR",
    "كومباكت_جسون_فورماتير_يول_ستيل_CRLF": "compact_json.formatter.EolStyle.CRLF",
    "كومباكت_جسون_فورماتير_يول_ستيل_LF": "compact_json.formatter.EolStyle.LF",
}

IMPORT_MODULES = ['compact_json', 'compact_json.formatter']
IMPORT_CHECK = r"(?<![\w.])(?:compact_json)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COMPACT_JSON_HELP = [
    "# compact_json - مكتبة compact_json للغة APL",
]

_COMPACT_JSON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _compact_json_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COMPACT_JSON_CONSTS:
        return COMPACT_JSON_CONSTS[word]
    if word in COMPACT_JSON_FUNCS:
        return COMPACT_JSON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COMPACT_JSON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COMPACT_JSON_TOKEN.sub(_compact_json_replace, text)
