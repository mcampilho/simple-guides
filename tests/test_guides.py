"""Tests: translation layers, text tables of every guide, and a build of every guide.

Run from the project folder:  python3 -m unittest discover -s tests
"""
import json
import os
import shutil
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)

import generate                  # noqa: E402
from core import i18n            # noqa: E402

OTHER_LANGS = [code for code in i18n.LANGUAGES if code != i18n.BASE]


def read_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


class TranslationLayers(unittest.TestCase):
    def tearDown(self):
        i18n.set_lang(i18n.BASE)

    def test_base_language_returns_the_text_without_context(self):
        i18n.set_lang(i18n.BASE)
        self.assertEqual(i18n.T("Hello"), "Hello")
        self.assertEqual(i18n.T("mild@@plural"), "mild")

    def test_base_language_records_phrases(self):
        i18n.set_lang(i18n.BASE)
        i18n.SEEN.clear()
        i18n.T("One")
        i18n.T("One")
        i18n.T("Two")
        self.assertEqual(i18n.SEEN, ["One", "Two"])

    def test_missing_phrase_is_reported_and_falls_back_to_english(self):
        i18n.set_lang("pt")
        self.assertEqual(i18n.T("Surely not translated@@ctx"), "Surely not translated")
        self.assertIn("Surely not translated@@ctx", i18n.MISSING)

    def test_numbers_are_never_reported(self):
        i18n.set_lang("pt")
        i18n.T("50 %")
        self.assertEqual(i18n.MISSING, set())

    def test_common_layer(self):
        i18n.set_lang("pt")
        self.assertEqual(i18n.T("Part {n} of {total}"), "Parte {n} de {total}")

    def test_unknown_language(self):
        with self.assertRaises(ValueError):
            i18n.set_lang("xx")


class TextTables(unittest.TestCase):
    def test_every_guide_has_consistent_tables(self):
        common = {lang: set(read_json(os.path.join(i18n.COMMON_DIR, f"{lang}.json"))) for lang in OTHER_LANGS}
        for slug in generate.list_guides():
            folder = os.path.join(generate.GUIDES_DIR, slug, "i18n")
            phrases = set(read_json(os.path.join(folder, "_phrases.json")))
            for lang in OTHER_LANGS:
                table = read_json(os.path.join(folder, f"{lang}.json"))
                with self.subTest(guide=slug, lang=lang):
                    unused = [k for k in set(table) - phrases if any(c.isalpha() for c in k)]
                    self.assertEqual(sorted(unused), [], "keys not used by the pages")
                    self.assertEqual(sorted(phrases - set(table) - common[lang]), [], "phrases not translated")
                    self.assertEqual([k for k, v in table.items() if not v], [], "empty translations")

    def test_phrase_lists_are_up_to_date(self):
        with tempfile.TemporaryDirectory() as tmp:
            for slug in generate.list_guides():
                with self.subTest(guide=slug):
                    stored = read_json(os.path.join(generate.GUIDES_DIR, slug, "i18n", "_phrases.json"))
                    self.assertEqual(generate.phrases_of(slug, tmp), stored,
                                     f"run: python3 generate.py --guide {slug} --collect")


class Guides(unittest.TestCase):
    def test_every_guide_builds_in_every_language(self):
        with tempfile.TemporaryDirectory() as tmp:
            for slug in generate.list_guides():
                for lang in generate.load_config(slug)["languages"]:
                    with self.subTest(guide=slug, lang=lang):
                        missing, warnings = generate.build(slug, lang, tmp, png=False, pdf=False)
                        self.assertEqual(missing, [])
                        self.assertEqual(warnings, [])

    def test_guide_languages_are_known(self):
        for slug in generate.list_guides():
            self.assertTrue(set(generate.load_config(slug)["languages"]) <= set(i18n.LANGUAGES), slug)


class Html(unittest.TestCase):
    def test_reader_pages_and_portal(self):
        slug = generate.list_guides()[0]
        cfg = generate.load_config(slug)
        with tempfile.TemporaryDirectory() as tmp:
            for lang in cfg["languages"]:
                generate.build(slug, lang, tmp, png=False, pdf=False)
            generate.build_portal(tmp)
            for lang in cfg["languages"]:
                with self.subTest(lang=lang):
                    with open(os.path.join(tmp, slug, lang, "index.html"), encoding="utf-8") as fh:
                        page = fh.read()
                    self.assertEqual(page.count('<section class="page"'), len(cfg["pages"]))
                    self.assertIn(f'<html lang="{lang}">', page)
                    self.assertNotIn('<svg xmlns="http://www.w3.org/2000/svg" width=', page)  # CSS scales it
                    self.assertNotIn("@@", page)
                    with open(os.path.join(tmp, generate.portal_name(lang)), encoding="utf-8") as fh:
                        portal = fh.read()
                    self.assertIn(f"{slug}/{lang}/index.html", portal)

    def test_no_html_option_writes_nothing(self):
        slug = generate.list_guides()[0]
        with tempfile.TemporaryDirectory() as tmp:
            generate.build(slug, i18n.BASE, tmp, png=False, pdf=False, html=False)
            self.assertFalse(os.path.exists(os.path.join(tmp, slug, i18n.BASE, "index.html")))


class Template(unittest.TestCase):
    def test_template_builds_as_a_guide(self):
        old = generate.GUIDES_DIR
        with tempfile.TemporaryDirectory() as tmp:
            try:
                generate.GUIDES_DIR = os.path.join(tmp, "guides")
                shutil.copytree(generate.TEMPLATE_DIR, os.path.join(generate.GUIDES_DIR, "example"))
                for lang in i18n.LANGUAGES:
                    with self.subTest(lang=lang):
                        missing, warnings = generate.build("example", lang, tmp, png=False, pdf=False)
                        self.assertEqual(missing, [])
                        self.assertEqual(warnings, [])
            finally:
                generate.GUIDES_DIR = old


if __name__ == "__main__":
    unittest.main()
