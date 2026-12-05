"""مولّد تلقائياً — مكتبة mkdocs_static_i18n لـ APL.

مكتبة mkdocs_static_i18n للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mkdocs_static_i18n، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MKDOCS_STATIC_I18N_FUNCS = {
    "مكدوكس_ستاتيك_تعريب_إعداد_I_18_ن_بلوجين_إعداد": "mkdocs_static_i18n.config.I18nPluginConfig",
    "مكدوكس_ستاتيك_تعريب_إعداد_I_18_ن_بلوجين_إعداد_فاليدات": "mkdocs_static_i18n.config.I18nPluginConfig.validate",
    "مكدوكس_ستاتيك_تعريب_إعداد_I_18_ن_بلوجين_لانجواج": "mkdocs_static_i18n.config.I18nPluginLanguage",
    "مكدوكس_ستاتيك_تعريب_إعداد_I_18_ن_بلوجين_لانجواج_فاليدات": "mkdocs_static_i18n.config.I18nPluginLanguage.validate",
    "مكدوكس_ستاتيك_تعريب_إعداد_لغة": "mkdocs_static_i18n.config.Locale",
    "مكدوكس_ستاتيك_تعريب_إعداد_لغة_شغّل_فاليداتيون": "mkdocs_static_i18n.config.Locale.run_validation",
    "مكدوكس_ستاتيك_تعريب_بلوجين_تعريب": "mkdocs_static_i18n.plugin.I18n",
    "مكدوكس_ستاتيك_تعريب_بلوجين_تعريب_عند_إعداد": "mkdocs_static_i18n.plugin.I18n.on_config",
    "مكدوكس_ستاتيك_تعريب_بلوجين_تعريب_عند_باج_كونتيكست": "mkdocs_static_i18n.plugin.I18n.on_page_context",
    "مكدوكس_ستاتيك_تعريب_بلوجين_تعريب_عند_باج_ماركدون": "mkdocs_static_i18n.plugin.I18n.on_page_markdown",
    "مكدوكس_ستاتيك_تعريب_بلوجين_تعريب_عند_بوست_باج": "mkdocs_static_i18n.plugin.I18n.on_post_page",
    "مكدوكس_ستاتيك_تعريب_بلوجين_تعريب_عند_بوست_بويلد": "mkdocs_static_i18n.plugin.I18n.on_post_build",
    "مكدوكس_ستاتيك_تعريب_بلوجين_تعريب_عند_تيمبلات_كونتيكست": "mkdocs_static_i18n.plugin.I18n.on_template_context",
    "مكدوكس_ستاتيك_تعريب_بلوجين_تعريب_عند_فيليس": "mkdocs_static_i18n.plugin.I18n.on_files",
    "مكدوكس_ستاتيك_تعريب_بلوجين_تعريب_عند_ناف": "mkdocs_static_i18n.plugin.I18n.on_nav",
    "مكدوكس_ستاتيك_تعريب_بلوجين_تعريب_عند_ينف": "mkdocs_static_i18n.plugin.I18n.on_env",
    "مكدوكس_ستاتيك_تعريب_ريكونفيجور_يكستينديد_بلوجين": "mkdocs_static_i18n.reconfigure.ExtendedPlugin",
    "مكدوكس_ستاتيك_تعريب_ريكونفيجور_يكستينديد_بلوجين_ابلي_وسير_ثيم_وفيريديس": "mkdocs_static_i18n.reconfigure.ExtendedPlugin.apply_user_theme_overrides",
    "مكدوكس_ستاتيك_تعريب_ريكونفيجور_يكستينديد_بلوجين_ابلي_وسير_وفيريديس": "mkdocs_static_i18n.reconfigure.ExtendedPlugin.apply_user_overrides",
    "مكدوكس_ستاتيك_تعريب_ريكونفيجور_يكستينديد_بلوجين_جلب_لانجواج_إعداد": "mkdocs_static_i18n.reconfigure.ExtendedPlugin.get_language_config",
    "مكدوكس_ستاتيك_تعريب_ريكونفيجور_يكستينديد_بلوجين_ريسيت_إلى_وريجينال_إعداد": "mkdocs_static_i18n.reconfigure.ExtendedPlugin.reset_to_original_config",
    "مكدوكس_ستاتيك_تعريب_ريكونفيجور_يكستينديد_بلوجين_ريكونفيجور_باج_كونتيكست": "mkdocs_static_i18n.reconfigure.ExtendedPlugin.reconfigure_page_context",
    "مكدوكس_ستاتيك_تعريب_ريكونفيجور_يكستينديد_بلوجين_ريكونفيجور_سيرتش_بلوجين": "mkdocs_static_i18n.reconfigure.ExtendedPlugin.reconfigure_search_plugin",
    "مكدوكس_ستاتيك_تعريب_ريكونفيجور_يكستينديد_بلوجين_ريكونفيجور_سيرتش_دوبليكاتيس": "mkdocs_static_i18n.reconfigure.ExtendedPlugin.reconfigure_search_duplicates",
    "مكدوكس_ستاتيك_تعريب_ريكونفيجور_يكستينديد_بلوجين_ريكونفيجور_سيرتش_فهرس": "mkdocs_static_i18n.reconfigure.ExtendedPlugin.reconfigure_search_index",
    "مكدوكس_ستاتيك_تعريب_ريكونفيجور_يكستينديد_بلوجين_ريكونفيجور_فيليس": "mkdocs_static_i18n.reconfigure.ExtendedPlugin.reconfigure_files",
    "مكدوكس_ستاتيك_تعريب_ريكونفيجور_يكستينديد_بلوجين_ريكونفيجور_فيليس_التيرناتيس": "mkdocs_static_i18n.reconfigure.ExtendedPlugin.reconfigure_files_alternates",
    "مكدوكس_ستاتيك_تعريب_ريكونفيجور_يكستينديد_بلوجين_ريكونفيجور_ماتيريال_بلوج": "mkdocs_static_i18n.reconfigure.ExtendedPlugin.reconfigure_material_blog",
    "مكدوكس_ستاتيك_تعريب_ريكونفيجور_يكستينديد_بلوجين_ريكونفيجور_ماتيريال_ثيم": "mkdocs_static_i18n.reconfigure.ExtendedPlugin.reconfigure_material_theme",
    "مكدوكس_ستاتيك_تعريب_ريكونفيجور_يكستينديد_بلوجين_ريكونفيجور_مكدوكس_إعداد": "mkdocs_static_i18n.reconfigure.ExtendedPlugin.reconfigure_mkdocs_config",
    "مكدوكس_ستاتيك_تعريب_ريكونفيجور_يكستينديد_بلوجين_ريكونفيجور_مكدوكس_ثيم": "mkdocs_static_i18n.reconfigure.ExtendedPlugin.reconfigure_mkdocs_theme",
    "مكدوكس_ستاتيك_تعريب_ريكونفيجور_يكستينديد_بلوجين_ريكونفيجور_نافيجاتيون": "mkdocs_static_i18n.reconfigure.ExtendedPlugin.reconfigure_navigation",
    "مكدوكس_ستاتيك_تعريب_ريكونفيجور_يكستينديد_بلوجين_ريكونفيجور_ويث_بدف_بلوجين": "mkdocs_static_i18n.reconfigure.ExtendedPlugin.reconfigure_with_pdf_plugin",
    "مكدوكس_ستاتيك_تعريب_ريكونفيجور_يكستينديد_بلوجين_ساف_وريجينال_إعداد": "mkdocs_static_i18n.reconfigure.ExtendedPlugin.save_original_config",
    "مكدوكس_ستاتيك_تعريب_ريكونفيجور_يكستينديد_بلوجين_مدّد_سيرتش_ينتريس": "mkdocs_static_i18n.reconfigure.ExtendedPlugin.extend_search_entries",
    "مكدوكس_ستاتيك_تعريب_سوفيكس_I_18_ن_فيليس": "mkdocs_static_i18n.suffix.I18nFiles",
    "مكدوكس_ستاتيك_تعريب_سوفيكس_I_18_ن_فيليس_جلب_ملف_فروم_مسار": "mkdocs_static_i18n.suffix.I18nFiles.get_file_from_path",
    "مكدوكس_ستاتيك_تعريب_سوفيكس_إنشاء_تعريب_ملف": "mkdocs_static_i18n.suffix.create_i18n_file",
    "مكدوكس_ستاتيك_تعريب_فولدير_I_18_ن_فيليس": "mkdocs_static_i18n.folder.I18nFiles",
    "مكدوكس_ستاتيك_تعريب_فولدير_I_18_ن_فيليس_جلب_ملف_فروم_مسار": "mkdocs_static_i18n.folder.I18nFiles.get_file_from_path",
    "مكدوكس_ستاتيك_تعريب_فولدير_إنشاء_تعريب_ملف": "mkdocs_static_i18n.folder.create_i18n_file",
    "مكدوكس_ستاتيك_تعريب_فولدير_ريكونفيجور_نافيجاتيون": "mkdocs_static_i18n.folder.reconfigure_navigation",
    "مكدوكس_ستاتيك_تعريب_هل_ريلاتيف_إلى": "mkdocs_static_i18n.is_relative_to",
    "مكدوكس_ستاتيك_تعريب_وتيلس_I_18_ن_تسجيل_صفّي": "mkdocs_static_i18n.utils.I18nLoggingFilter",
    "مكدوكس_ستاتيك_تعريب_وتيلس_جلب_بلوجين": "mkdocs_static_i18n.utils.get_plugin",
}

MKDOCS_STATIC_I18N_CONSTS = {
}

IMPORT_MODULES = ['mkdocs_static_i18n', 'mkdocs_static_i18n.config', 'mkdocs_static_i18n.folder', 'mkdocs_static_i18n.plugin', 'mkdocs_static_i18n.reconfigure', 'mkdocs_static_i18n.suffix', 'mkdocs_static_i18n.utils']
IMPORT_CHECK = r"(?<![\w.])(?:mkdocs_static_i18n)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MKDOCS_STATIC_I18N_HELP = [
    "# mkdocs_static_i18n - مكتبة mkdocs_static_i18n للغة APL",
]

_MKDOCS_STATIC_I18N_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mkdocs_static_i18n_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MKDOCS_STATIC_I18N_CONSTS:
        return MKDOCS_STATIC_I18N_CONSTS[word]
    if word in MKDOCS_STATIC_I18N_FUNCS:
        return MKDOCS_STATIC_I18N_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MKDOCS_STATIC_I18N_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MKDOCS_STATIC_I18N_TOKEN.sub(_mkdocs_static_i18n_replace, text)
