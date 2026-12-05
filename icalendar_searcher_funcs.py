"""مولّد تلقائياً — مكتبة icalendar_searcher لـ APL.

مكتبة icalendar_searcher للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية icalendar_searcher، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ICALENDAR_SEARCHER_FUNCS = {
    "يكاليندار_سيرتشير_سيرتشير_سيرتشير": "icalendar_searcher.searcher.Searcher",
    "يكاليندار_سيرتشير_سيرتشير_سيرتشير_أضف_بروبيرتي_صفّي": "icalendar_searcher.searcher.Searcher.add_property_filter",
    "يكاليندار_سيرتشير_سيرتشير_سيرتشير_أضف_رتّب_مفتاح": "icalendar_searcher.searcher.Searcher.add_sort_key",
    "يكاليندار_سيرتشير_سيرتشير_سيرتشير_تشيك_كومبونينت": "icalendar_searcher.searcher.Searcher.check_component",
    "يكاليندار_سيرتشير_سيرتشير_سيرتشير_رتّب": "icalendar_searcher.searcher.Searcher.sort",
    "يكاليندار_سيرتشير_سيرتشير_سيرتشير_رتّب_كاليندار": "icalendar_searcher.searcher.Searcher.sort_calendar",
    "يكاليندار_سيرتشير_سيرتشير_سيرتشير_سورتينج_قيمة": "icalendar_searcher.searcher.Searcher.sorting_value",
    "يكاليندار_سيرتشير_سيرتشير_سيرتشير_صفّي": "icalendar_searcher.searcher.Searcher.filter",
    "يكاليندار_سيرتشير_سيرتشير_سيرتشير_صفّي_كاليندار": "icalendar_searcher.searcher.Searcher.filter_calendar",
    "يكاليندار_سيرتشير_فاصلة_قائمة_رتّب_قيمة": "icalendar_searcher.comma_list.sort_value",
    "يكاليندار_سيرتشير_فاصلة_قائمة_ستور_صفّي_قيمة": "icalendar_searcher.comma_list.store_filter_value",
    "يكاليندار_سيرتشير_فاصلة_قائمة_مطابقات": "icalendar_searcher.comma_list.matches",
    "يكاليندار_سيرتشير_فاصلة_قائمة_هل_بلورال_رتّب_مفتاح": "icalendar_searcher.comma_list.is_plural_sort_key",
    "يكاليندار_سيرتشير_فاصلة_قائمة_هل_فاصلة_قائمة_مفتاح": "icalendar_searcher.comma_list.is_comma_list_key",
    "يكاليندار_سيرتشير_فيلتيرس_صفّي_ميكسين": "icalendar_searcher.filters.FilterMixin",
    "يكاليندار_سيرتشير_كولاتيون_جلب_رتّب_مفتاح_فونكتيون": "icalendar_searcher.collation.get_sort_key_function",
    "يكاليندار_سيرتشير_كولاتيون_جلب_كولاتيون_فونكتيون": "icalendar_searcher.collation.get_collation_function",
    "يكاليندار_سيرتشير_كولاتيون_جلب_يكواليتي_فونكتيون": "icalendar_searcher.collation.get_equality_function",
    "يكاليندار_سيرتشير_كولاتيون_كولاتيون": "icalendar_searcher.collation.Collation",
    "يكاليندار_سيرتشير_كولاتيون_كولاتيون_خطأ": "icalendar_searcher.collation.CollationError",
}

ICALENDAR_SEARCHER_CONSTS = {
    "يكاليندار_سيرتشير_سيرتشير_TYPE_تشيكينج": "icalendar_searcher.searcher.TYPE_CHECKING",
    "يكاليندار_سيرتشير_كولاتيون_HAS_PYICU": "icalendar_searcher.collation.HAS_PYICU",
    "يكاليندار_سيرتشير_كولاتيون_كولاتيون_سيمبل": "icalendar_searcher.collation.Collation.SIMPLE",
    "يكاليندار_سيرتشير_كولاتيون_كولاتيون_لغة": "icalendar_searcher.collation.Collation.LOCALE",
    "يكاليندار_سيرتشير_كولاتيون_كولاتيون_ونيكود": "icalendar_searcher.collation.Collation.UNICODE",
}

IMPORT_MODULES = ['icalendar_searcher', 'icalendar_searcher.collation', 'icalendar_searcher.comma_list', 'icalendar_searcher.filters', 'icalendar_searcher.searcher']
IMPORT_CHECK = r"(?<![\w.])(?:icalendar_searcher)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ICALENDAR_SEARCHER_HELP = [
    "# icalendar_searcher - مكتبة icalendar_searcher للغة APL",
]

_ICALENDAR_SEARCHER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _icalendar_searcher_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ICALENDAR_SEARCHER_CONSTS:
        return ICALENDAR_SEARCHER_CONSTS[word]
    if word in ICALENDAR_SEARCHER_FUNCS:
        return ICALENDAR_SEARCHER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ICALENDAR_SEARCHER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ICALENDAR_SEARCHER_TOKEN.sub(_icalendar_searcher_replace, text)
