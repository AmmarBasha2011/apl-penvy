"""مولّد تلقائياً — مكتبة penvy لـ APL.

مكتبة penvy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية penvy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PENVY_FUNCS = {
    "بينفي_بينفي_إعداد_بينفي_إعداد": "penvy.PenvyConfig.PenvyConfig",
    "بينفي_بينفي_إعداد_بينفي_إعداد_جلب_باراميتيرس": "penvy.PenvyConfig.PenvyConfig.get_parameters",
    "بينفي_بينفي_إعداد_بينفي_إعداد_جلب_باراميتيرس_ريسولفيرس": "penvy.PenvyConfig.PenvyConfig.get_parameters_resolvers",
    "بينفي_بينفي_إعداد_بينفي_إعداد_جلب_تشيكس": "penvy.PenvyConfig.PenvyConfig.get_checks",
    "بينفي_بينفي_إعداد_بينفي_إعداد_جلب_تير_دون_ستيبس": "penvy.PenvyConfig.PenvyConfig.get_tear_down_steps",
    "بينفي_بينفي_إعداد_بينفي_إعداد_جلب_سيتوب_ستيبس": "penvy.PenvyConfig.PenvyConfig.get_setup_steps",
    "بينفي_تومل_تز_تومل_تز": "penvy.toml.tz.TomlTz",
    "بينفي_تومل_تز_تومل_تز_تزنام": "penvy.toml.tz.TomlTz.tzname",
    "بينفي_تومل_تز_تومل_تز_دست": "penvy.toml.tz.TomlTz.dst",
    "بينفي_تومل_تز_تومل_تز_وتكوفسيت": "penvy.toml.tz.TomlTz.utcoffset",
    "بينفي_تومل_ديكودير_تومل_بريسيرف_كومينت_ديكودير": "penvy.toml.decoder.TomlPreserveCommentDecoder",
    "بينفي_تومل_ديكودير_تومل_بريسيرف_كومينت_ديكودير_بريسيرف_كومينت": "penvy.toml.decoder.TomlPreserveCommentDecoder.preserve_comment",
    "بينفي_تومل_ديكودير_تومل_بريسيرف_كومينت_ديكودير_يمبيد_كومينتس": "penvy.toml.decoder.TomlPreserveCommentDecoder.embed_comments",
    "بينفي_تومل_ديكودير_تومل_ديكود_خطأ": "penvy.toml.decoder.TomlDecodeError",
    "بينفي_تومل_ديكودير_تومل_ديكودير": "penvy.toml.decoder.TomlDecoder",
    "بينفي_تومل_ديكودير_تومل_ديكودير_باونديد_نص": "penvy.toml.decoder.TomlDecoder.bounded_string",
    "بينفي_تومل_ديكودير_تومل_ديكودير_بريسيرف_كومينت": "penvy.toml.decoder.TomlDecoder.preserve_comment",
    "بينفي_تومل_ديكودير_تومل_ديكودير_جلب_يمبتي_تابل": "penvy.toml.decoder.TomlDecoder.get_empty_table",
    "بينفي_تومل_ديكودير_تومل_ديكودير_جلب_يمبتي_ينلين_تابل": "penvy.toml.decoder.TomlDecoder.get_empty_inline_table",
    "بينفي_تومل_ديكودير_تومل_ديكودير_حمّل_اري": "penvy.toml.decoder.TomlDecoder.load_array",
    "بينفي_تومل_ديكودير_تومل_ديكودير_حمّل_سطر": "penvy.toml.decoder.TomlDecoder.load_line",
    "بينفي_تومل_ديكودير_تومل_ديكودير_حمّل_قيمة": "penvy.toml.decoder.TomlDecoder.load_value",
    "بينفي_تومل_ديكودير_تومل_ديكودير_حمّل_ينلين_وبجيكت": "penvy.toml.decoder.TomlDecoder.load_inline_object",
    "بينفي_تومل_ديكودير_تومل_ديكودير_يمبيد_كومينتس": "penvy.toml.decoder.TomlDecoder.embed_comments",
    "بينفي_تومل_ديكودير_حمّل": "penvy.toml.decoder.load",
    "بينفي_تومل_ديكودير_كومينت_قيمة": "penvy.toml.decoder.CommentValue",
    "بينفي_تومل_ديكودير_كومينت_قيمة_فرّغ": "penvy.toml.decoder.CommentValue.dump",
    "بينفي_تومل_ديكودير_لودس": "penvy.toml.decoder.loads",
    "بينفي_تومل_ديكودير_ينلين_تابل_قاموس": "penvy.toml.decoder.InlineTableDict",
    "بينفي_تومل_ورديريد_تومل_ورديريد_ديكودير": "penvy.toml.ordered.TomlOrderedDecoder",
    "بينفي_تومل_ورديريد_تومل_ورديريد_ينكودير": "penvy.toml.ordered.TomlOrderedEncoder",
    "بينفي_تومل_ينكودير_تومل_اري_سيباراتور_ينكودير": "penvy.toml.encoder.TomlArraySeparatorEncoder",
    "بينفي_تومل_ينكودير_تومل_اري_سيباراتور_ينكودير_فرّغ_قائمة": "penvy.toml.encoder.TomlArraySeparatorEncoder.dump_list",
    "بينفي_تومل_ينكودير_تومل_باثليب_ينكودير": "penvy.toml.encoder.TomlPathlibEncoder",
    "بينفي_تومل_ينكودير_تومل_باثليب_ينكودير_فرّغ_قيمة": "penvy.toml.encoder.TomlPathlibEncoder.dump_value",
    "بينفي_تومل_ينكودير_تومل_بريسيرف_كومينت_ينكودير": "penvy.toml.encoder.TomlPreserveCommentEncoder",
    "بينفي_تومل_ينكودير_تومل_بريسيرف_ينلين_قاموس_ينكودير": "penvy.toml.encoder.TomlPreserveInlineDictEncoder",
    "بينفي_تومل_ينكودير_تومل_نومبي_ينكودير": "penvy.toml.encoder.TomlNumpyEncoder",
    "بينفي_تومل_ينكودير_تومل_ينكودير": "penvy.toml.encoder.TomlEncoder",
    "بينفي_تومل_ينكودير_تومل_ينكودير_جلب_يمبتي_تابل": "penvy.toml.encoder.TomlEncoder.get_empty_table",
    "بينفي_تومل_ينكودير_تومل_ينكودير_فرّغ_سيكتيونس": "penvy.toml.encoder.TomlEncoder.dump_sections",
    "بينفي_تومل_ينكودير_تومل_ينكودير_فرّغ_قائمة": "penvy.toml.encoder.TomlEncoder.dump_list",
    "بينفي_تومل_ينكودير_تومل_ينكودير_فرّغ_قيمة": "penvy.toml.encoder.TomlEncoder.dump_value",
    "بينفي_تومل_ينكودير_تومل_ينكودير_فرّغ_ينلين_تابل": "penvy.toml.encoder.TomlEncoder.dump_inline_table",
    "بينفي_تومل_ينكودير_دومبس": "penvy.toml.encoder.dumps",
    "بينفي_تومل_ينكودير_فرّغ": "penvy.toml.encoder.dump",
    "بينفي_ليبروت_جلب_ليبروت": "penvy.libroot.get_libroot",
    "بينفي_ينيت_مين": "penvy.init.main",
}

PENVY_CONSTS = {
}

IMPORT_MODULES = ['penvy', 'penvy.PenvyConfig', 'penvy.init', 'penvy.libroot', 'penvy.toml.decoder', 'penvy.toml.encoder', 'penvy.toml.ordered', 'penvy.toml.tz']
IMPORT_CHECK = r"(?<![\w.])(?:penvy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PENVY_HELP = [
    "# penvy - مكتبة penvy للغة APL",
]

_PENVY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _penvy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PENVY_CONSTS:
        return PENVY_CONSTS[word]
    if word in PENVY_FUNCS:
        return PENVY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PENVY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PENVY_TOKEN.sub(_penvy_replace, text)
