"""مولّد تلقائياً — مكتبة spin لـ APL.

مكتبة spin للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية spin، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPIN_FUNCS = {
    "سبين_سيكتيونيد_هيلب_سيكتيونيد_هيلب_جمّع": "spin.sectioned_help.SectionedHelpGroup",
    "سبين_سيكتيونيد_هيلب_سيكتيونيد_هيلب_جمّع_أضف_كوماند": "spin.sectioned_help.SectionedHelpGroup.add_command",
    "سبين_سيكتيونيد_هيلب_سيكتيونيد_هيلب_جمّع_فورمات_كوماندس": "spin.sectioned_help.SectionedHelpGroup.format_commands",
    "سبين_كمدس_ميسون_جكوف_ريبورت_فورمات": "spin.cmds.meson.GcovReportFormat",
    "سبين_كمدس_ميسون_هل_يديتابل_ينستال": "spin.cmds.meson.is_editable_install",
    "سبين_كمدس_ميسون_يديتابل_ينستال_مسار": "spin.cmds.meson.editable_install_path",
    "سبين_كمدس_وتيل_جلب_إعداد": "spin.cmds.util.get_config",
    "سبين_كمدس_وتيل_جلب_كوماندس": "spin.cmds.util.get_commands",
    "سبين_كمدس_وتيل_شغّل": "spin.cmds.util.run",
    "سبين_كمدس_وتيل_مدّد_كوماند": "spin.cmds.util.extend_command",
    "سبين_كولور_فورمات_ريجيكسب_فورماتير": "spin.color_format.RegexpFormatter",
    "سبين_كولور_فورمات_كولور_هيلب_فورماتير": "spin.color_format.ColorHelpFormatter",
    "سبين_كولور_فورمات_كولور_هيلب_فورماتير_اكتب_دل": "spin.color_format.ColorHelpFormatter.write_dl",
    "سبين_كولور_فورمات_كولور_هيلب_فورماتير_اكتب_هيدينج": "spin.color_format.ColorHelpFormatter.write_heading",
    "سبين_كولور_فورمات_كولور_هيلب_فورماتير_اكتب_وساج": "spin.color_format.ColorHelpFormatter.write_usage",
    "سبين_كونتينيرس_دوت_قاموس": "spin.containers.DotDict",
}

SPIN_CONSTS = {
    "سبين_كمدس_ميسون_افتراضي_بريفيكس": "spin.cmds.meson.DEFAULT_PREFIX",
}

IMPORT_MODULES = ['spin', 'spin.cmds.meson', 'spin.cmds.util', 'spin.color_format', 'spin.containers', 'spin.sectioned_help']
IMPORT_CHECK = r"(?<![\w.])(?:spin)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPIN_HELP = [
    "# spin - مكتبة spin للغة APL",
]

_SPIN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _spin_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPIN_CONSTS:
        return SPIN_CONSTS[word]
    if word in SPIN_FUNCS:
        return SPIN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPIN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPIN_TOKEN.sub(_spin_replace, text)
