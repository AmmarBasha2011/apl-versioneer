"""مولّد تلقائياً — مكتبة versioneer لـ APL.

مكتبة versioneer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية versioneer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VERSIONEER_FUNCS = {
    "فيرسيونير_اكتب_إلى_فيرسيون_ملف": "versioneer.write_to_version_file",
    "فيرسيونير_بيب_440_قسّم_بوست": "versioneer.pep440_split_post",
    "فيرسيونير_جلب_إعداد_فروم_روت": "versioneer.get_config_from_root",
    "فيرسيونير_جلب_روت": "versioneer.get_root",
    "فيرسيونير_جلب_فيرسيون": "versioneer.get_version",
    "فيرسيونير_جلب_فيرسيونس": "versioneer.get_versions",
    "فيرسيونير_جلب_كمدكلاس": "versioneer.get_cmdclass",
    "فيرسيونير_جيت_بيسيس_فروم_فكس": "versioneer.git_pieces_from_vcs",
    "فيرسيونير_جيت_جلب_كيوردس": "versioneer.git_get_keywords",
    "فيرسيونير_جيت_فيرسيونس_فروم_كيوردس": "versioneer.git_versions_from_keywords",
    "فيرسيونير_دو_سيتوب": "versioneer.do_setup",
    "فيرسيونير_دو_فكس_ينستال": "versioneer.do_vcs_install",
    "فيرسيونير_ديتيكت_ينستاليد_فيرسيون": "versioneer.detect_installed_version",
    "فيرسيونير_ريجيستير_فكس_هاندلير": "versioneer.register_vcs_handler",
    "فيرسيونير_ريندير": "versioneer.render",
    "فيرسيونير_ريندير_بيب_440": "versioneer.render_pep440",
    "فيرسيونير_ريندير_بيب_440_بر": "versioneer.render_pep440_pre",
    "فيرسيونير_ريندير_بيب_440_برانتش": "versioneer.render_pep440_branch",
    "فيرسيونير_ريندير_بيب_440_بوست": "versioneer.render_pep440_post",
    "فيرسيونير_ريندير_بيب_440_بوست_برانتش": "versioneer.render_pep440_post_branch",
    "فيرسيونير_ريندير_بيب_440_ولد": "versioneer.render_pep440_old",
    "فيرسيونير_ريندير_جيت_ديسكريب": "versioneer.render_git_describe",
    "فيرسيونير_ريندير_جيت_ديسكريب_لونج": "versioneer.render_git_describe_long",
    "فيرسيونير_زائد_ور_دوت": "versioneer.plus_or_dot",
    "فيرسيونير_سكان_سيتوب_بي": "versioneer.scan_setup_py",
    "فيرسيونير_سيتوب_كوماند": "versioneer.setup_command",
    "فيرسيونير_شغّل_كوماند": "versioneer.run_command",
    "فيرسيونير_فيرسيونس_فروم_بارينتدير": "versioneer.versions_from_parentdir",
    "فيرسيونير_فيرسيونس_فروم_ملف": "versioneer.versions_from_file",
    "فيرسيونير_فيرسيونير_إعداد": "versioneer.VersioneerConfig",
    "فيرسيونير_فيرسيونير_باد_روت_خطأ": "versioneer.VersioneerBadRootError",
    "فيرسيونير_فيندور": "versioneer.vendor",
    "فيرسيونير_مين": "versioneer.main",
    "فيرسيونير_نوت_ثيس_ميثود": "versioneer.NotThisMethod",
}

VERSIONEER_CONSTS = {
    "فيرسيونير_INIT_PY_سنيبيت": "versioneer.INIT_PY_SNIPPET",
    "فيرسيونير_OLD_سنيبيت": "versioneer.OLD_SNIPPET",
    "فيرسيونير_SHORT_فيرسيون_PY": "versioneer.SHORT_VERSION_PY",
    "فيرسيونير_إعداد_ERROR": "versioneer.CONFIG_ERROR",
    "فيرسيونير_عينة_إعداد": "versioneer.SAMPLE_CONFIG",
    "فيرسيونير_فيرسيونير": "versioneer.VERSIONEER",
    "فيرسيونير_فيرسيونير_بيب518": "versioneer.VERSIONEER_PEP518",
}

IMPORT_MODULES = ['versioneer']
IMPORT_CHECK = r"(?<![\w.])(?:versioneer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VERSIONEER_HELP = [
    "# versioneer - مكتبة versioneer للغة APL",
]

_VERSIONEER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _versioneer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VERSIONEER_CONSTS:
        return VERSIONEER_CONSTS[word]
    if word in VERSIONEER_FUNCS:
        return VERSIONEER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VERSIONEER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VERSIONEER_TOKEN.sub(_versioneer_replace, text)
