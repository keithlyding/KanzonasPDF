"""KanzonasPDF in Spanish, Italian, Simplified Chinese, German and French: every text in the code
that goes through tr() has a translation in each with the same {fields}; the .po reader; the
language setting; Qt's own words.

    QT_QPA_PLATFORM=offscreen python -m unittest tests.test_translation
"""
import os
import sys
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtWidgets import QApplication  # noqa: E402

APP = QApplication.instance() or QApplication([])

from kanzonas import i18n  # noqa: E402


class Catalog(unittest.TestCase):
    def test_every_text_has_a_spanish_translation(self):
        missing, fields = i18n.untranslated("es")
        self.assertEqual(missing, [], "no Spanish for %d texts, e.g. %s" % (
            len(missing), missing[:5]))
        self.assertEqual(fields, [], "the {fields} differ: %s" % fields[:5])

    def test_every_text_has_an_italian_translation(self):
        missing, fields = i18n.untranslated("it")
        self.assertEqual(missing, [], "no Italian for %d texts, e.g. %s" % (
            len(missing), missing[:5]))
        self.assertEqual(fields, [], "the {fields} differ: %s" % fields[:5])

    def test_every_text_has_a_chinese_translation(self):
        missing, fields = i18n.untranslated("zh_CN")
        self.assertEqual(missing, [], "no Chinese for %d texts, e.g. %s" % (
            len(missing), missing[:5]))
        self.assertEqual(fields, [], "the {fields} differ: %s" % fields[:5])

    def test_every_text_has_a_german_translation(self):
        missing, fields = i18n.untranslated("de")
        self.assertEqual(missing, [], "no German for %d texts, e.g. %s" % (
            len(missing), missing[:5]))
        self.assertEqual(fields, [], "the {fields} differ: %s" % fields[:5])

    def test_every_text_has_a_french_translation(self):
        missing, fields = i18n.untranslated("fr")
        self.assertEqual(missing, [], "no French for %d texts, e.g. %s" % (
            len(missing), missing[:5]))
        self.assertEqual(fields, [], "the {fields} differ: %s" % fields[:5])

    def test_the_catalogs_keep_the_englishs_line_breaks(self):
        # (a message laid out on two lines stays on two lines)
        for lang in ("de", "fr"):
            for text, translated in i18n.load(lang).items():
                self.assertEqual(text.count("\n"), translated.count("\n"),
                                 "%s: %r -> %r" % (lang, text, translated))

    def test_the_catalogs_keep_the_englishs_accelerators(self):
        # a menu text with an &accelerator keeps exactly one in each translation ("A & B",
        # with a space after it, is a plain ampersand and no accelerator)
        def accelerators(s):
            return s.replace("&&", "").replace("& ", " ").count("&")

        for lang in ("es", "it", "zh_CN", "de", "fr"):
            for text, translated in i18n.load(lang).items():
                english = text.split(i18n.CTX)[-1]
                if accelerators(english) == 1:
                    self.assertEqual(accelerators(translated), 1,
                                     "%s: %r -> %r" % (lang, english, translated))

    def test_reading_a_po_file(self):
        src = ('msgid ""\nmsgstr ""\n"Language: es\\n"\n\n'
               'msgid "&File"\nmsgstr "&Archivo"\n\n'
               '#, fuzzy\nmsgid "Open"\nmsgstr "Abrir"\n\n'
               'msgid "Saved {name}"\nmsgstr "Se guardó {name}"\n\n'
               'msgid "Not yet"\nmsgstr ""\n\n'
               'msgid "Two\\n"\n"lines"\nmsgstr "Dos\\n"\n"líneas"\n')
        self.assertEqual(i18n.parse_po(src), {"&File": "&Archivo", "Saved {name}": "Se guardó {name}",
                                              "Two\nlines": "Dos\nlíneas"})

    def test_a_context_gives_the_same_english_its_own_translation(self):
        src = ('msgid "Trim"\nmsgstr "Recortar"\n\n'
               'msgctxt "ribbon"\nmsgid "Combine files"\nmsgstr "Combinar"\n\n'
               'msgid "Combine files"\nmsgstr "Combinar archivos"\n')
        cat = i18n.parse_po(src)
        self.assertEqual(cat, {"Trim": "Recortar", "Combine files": "Combinar archivos",
                               "ribbon" + i18n.CTX + "Combine files": "Combinar"})
        saved = dict(i18n._state)
        self.addCleanup(lambda: i18n._state.update(saved))
        i18n._state.update(lang="es", catalog=cat)
        self.assertEqual(i18n.tr("Combine files", ctx="ribbon"), "Combinar")
        self.assertEqual(i18n.tr("Combine files"), "Combinar archivos")
        self.assertEqual(i18n.tr("Trim", ctx="ribbon"), "Recortar")     # (none: the plain one)
        self.assertEqual(i18n.tr("New", ctx="ribbon"), "New")
        # the code's texts with a context are found with it
        self.assertIn("ribbon" + i18n.CTX + "Combine files", i18n.texts_in_code())


class Language(unittest.TestCase):
    def setUp(self):
        self.saved = dict(i18n._state)
        self.addCleanup(lambda: i18n._state.update(self.saved))

    def pick(self, env, system="en_US"):
        from PySide6.QtCore import QLocale
        i18n._state.update(lang=None, catalog={})
        with mock.patch.dict(os.environ, {"KANZONAS_LANG": env}), \
                mock.patch.object(i18n, "_system_language",
                                  lambda: i18n.code_of(QLocale(system))):
            return i18n.language()

    def test_automatic_follows_windows(self):
        self.assertEqual(self.pick("auto", "es_MX"), "es")
        self.assertEqual(self.pick("auto", "en_US"), "en")
        self.assertEqual(self.pick("auto", "it_IT"), "it")
        self.assertEqual(self.pick("auto", "it_CH"), "it")
        self.assertEqual(self.pick("auto", "pt_BR"), "en")      # no Portuguese: English

    def test_automatic_picks_german_and_french_in_every_country(self):
        for system in ("de_DE", "de_AT", "de_CH"):
            self.assertEqual(self.pick("auto", system), "de")
        for system in ("fr_FR", "fr_CA", "fr_BE", "fr_CH"):
            self.assertEqual(self.pick("auto", system), "fr")
        self.assertEqual(self.pick("de", "fr_FR"), "de")
        self.assertEqual(self.pick("fr", "en_US"), "fr")

    def test_automatic_picks_simplified_chinese_for_simplified_characters_only(self):
        self.assertEqual(self.pick("auto", "zh_CN"), "zh_CN")
        self.assertEqual(self.pick("auto", "zh_SG"), "zh_CN")
        self.assertEqual(self.pick("auto", "zh_TW"), "en")      # traditional: not yet
        self.assertEqual(self.pick("auto", "zh_HK"), "en")
        self.assertEqual(self.pick("zh_CN", "en_US"), "zh_CN")

    def test_chosen_language_wins(self):
        self.assertEqual(self.pick("es", "en_US"), "es")
        self.assertEqual(self.pick("en", "es_MX"), "en")
        self.assertEqual(self.pick("it", "en_US"), "it")
        self.assertEqual(self.pick("es", "it_IT"), "es")

    def test_preferences_offers_italian(self):
        self.assertEqual(i18n.LANGUAGES["it"], "Italiano")

    def test_english_is_the_text_itself_and_spanish_is_looked_up(self):
        self.pick("en")
        self.assertEqual(i18n.tr("Preferences"), "Preferences")
        self.pick("es")
        i18n._state["catalog"]["Preferences"] = "Preferencias"
        self.assertEqual(i18n.tr("Preferences"), "Preferencias")
        self.assertEqual(i18n.tr("Not in the catalog"), "Not in the catalog")

    def test_grid_units_are_shown_in_the_users_language(self):
        """The grid's units were once listed in English in the Italian Grid window."""
        from kanzonas import snapping
        self.pick("it")

        names = snapping.unit_names()

        self.assertEqual(names, {"in": "pollici", "mm": "millimetri", "pt": "punti"})

    def test_preferences_offers_simplified_chinese(self):
        self.assertEqual(i18n.LANGUAGES["zh_CN"], "简体中文")

    def test_qt_buttons_in_chinese(self):
        self.pick("zh_CN")
        t = i18n.install_qt(APP)
        if t is None:
            self.skipTest("Qt's Chinese translations aren't installed here")
        self.addCleanup(lambda: APP.removeTranslator(t))
        from PySide6.QtCore import QCoreApplication
        self.assertNotEqual(QCoreApplication.translate("QPlatformTheme", "&Yes"), "&Yes")

    def test_preferences_offers_german_and_french(self):
        self.assertEqual(i18n.LANGUAGES["de"], "Deutsch")
        self.assertEqual(i18n.LANGUAGES["fr"], "Français")

    def test_qt_buttons_and_keys_in_german_and_french(self):
        # (the menus show Qt's names of the keys, Strg+S in German, as the catalog's texts do)
        from PySide6.QtCore import QCoreApplication
        from PySide6.QtGui import QKeySequence
        for lang, ctrl in (("de", "Strg+S"), ("fr", "Ctrl+S")):
            self.pick(lang)
            t = i18n.install_qt(APP)
            if t is None:
                self.skipTest("Qt's %s translations aren't installed here" % lang)
            try:
                self.assertNotEqual(QCoreApplication.translate("QPlatformTheme", "&Yes"), "&Yes")
                if sys.platform != "darwin":        # (a Mac shows its key symbols)
                    self.assertEqual(QKeySequence("Ctrl+S").toString(QKeySequence.NativeText),
                                     ctrl)
            finally:
                APP.removeTranslator(t)

    def test_qt_buttons_in_spanish(self):
        self.pick("es")
        t = i18n.install_qt(APP)
        if t is None:
            self.skipTest("Qt's Spanish translations aren't installed here")
        self.addCleanup(lambda: APP.removeTranslator(t))
        from PySide6.QtCore import QCoreApplication
        self.assertNotEqual(QCoreApplication.translate("QPlatformTheme", "&Yes"), "&Yes")


if __name__ == "__main__":
    unittest.main()
