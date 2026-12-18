"""Unit tests for the ARDL Python tooling (stdlib unittest).
Run: python3 -I -m unittest discover -s tests   (from the KB root)
"""
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))

from ardl import search, taxonomy, validate  # noqa: E402
from ardl.common import norm_slug  # noqa: E402


class ExpandTest(unittest.TestCase):
    def test_korean_particles_and_mapping(self):
        ex = search.expand("볼륨버튼을 길게 누르면 손전등")
        for t in ("volume", "button", "long press", "flashlight", "torch"):
            self.assertIn(t, ex["en"])

    def test_compound_longest_first(self):
        ex = search.expand("상태표시줄 시계")
        self.assertIn("statusbar", ex["en"])
        self.assertIn("clock", ex["en"])

    def test_english_synonyms(self):
        ex = search.expand("navbar longpress")
        self.assertIn("navigation bar", ex["en"])
        self.assertIn("long press", ex["en"])

    def test_fts_query_is_safe(self):
        q = search._fts_query(['a"b', "x OR y", "status bar"])
        self.assertNotIn('a"b', q)
        self.assertIn('"status bar"', q)


class FilterTest(unittest.TestCase):
    def test_api_level(self):
        self.assertEqual(search.api_level("14"), 34)
        self.assertEqual(search.api_level(35), 35)
        self.assertEqual(search.api_level("android 16"), 36)

    def test_root_filter(self):
        f = {"root_requirement": "xposed"}
        self.assertFalse(search._passes(f, root="shizuku"))
        self.assertTrue(search._passes({"root_requirement": "adb"}, root="shizuku"))
        self.assertTrue(search._passes({"root_requirement": "root-shell"}, root="magisk"))
        self.assertFalse(search._passes({"root_requirement": "rom"}, root="root"))

    def test_android_range(self):
        f = {"android_min": 30, "android_max": 30}
        self.assertTrue(search._passes(f, android="11"))
        self.assertFalse(search._passes(f, android="14"))


class ReviewFixTest(unittest.TestCase):
    """Regression tests for defects from reports/independent_review.md."""

    def test_note_license_class(self):
        self.assertEqual(taxonomy.note_license_class("GPL-3.0-or-later"), "copyleft")
        self.assertEqual(taxonomy.note_license_class("Apache-2.0 (NOTICE.txt)"), "permissive")
        self.assertEqual(taxonomy.note_license_class("LGPL-3.0"), "weak-copyleft")
        self.assertEqual(taxonomy.note_license_class("Apache-2.0 (file headers say 'All rights reserved')"), "unknown")
        self.assertEqual(taxonomy.note_license_class("likely derived from LSPosed/DisableFlagSecure (GPL-3.0)"), "copyleft")
        self.assertEqual(taxonomy.note_license_class(None, "permissive"), "permissive")

    def test_license_filter_is_exact(self):
        self.assertFalse(search._passes({}, license="permissive", lic_class="copyleft"))
        self.assertFalse(search._passes({}, license="permissive", lic_class=None))
        self.assertFalse(search._passes({}, license="copyleft", lic_class="weak-copyleft"))
        self.assertTrue(search._passes({}, license="copyleft,weak-copyleft", lic_class="weak-copyleft"))

    def test_vendor_aliases(self):
        for v in ("oneui", "One UI", "samsung"):
            self.assertEqual(taxonomy.norm_vendor(v), "samsung")
        for v in ("hyperos", "miui", "redmi"):
            self.assertEqual(taxonomy.norm_vendor(v), "xiaomi")
        self.assertTrue(search._passes({"vendors": ["xiaomi"]}, vendor="hyperos"))
        self.assertFalse(search._passes({"vendors": ["samsung"]}, vendor="hyperos"))
        self.assertTrue(search._passes({"vendors": ["all"]}, vendor="coloros"))

    def test_root_negation(self):
        ex = search.expand("루트 없이 앱 동결")
        self.assertTrue(ex["no_root"])
        self.assertNotIn("root", ex["en"])
        self.assertTrue(search.expand("freeze apps without root")["no_root"])
        self.assertFalse(search.expand("루트 권한으로 앱 동결")["no_root"])

    def test_new_korean_terms(self):
        ex = search.expand("상단바 밝기 슬라이더 없애기")
        for t in ("status bar", "brightness", "slider", "hide"):
            self.assertIn(t, ex["en"])


class MiscTest(unittest.TestCase):
    def test_norm_slug(self):
        self.assertEqual(norm_slug("https://github.com/topjohnwu/Magisk.git"), "topjohnwu/Magisk")
        self.assertEqual(norm_slug("git@github.com:tiann/KernelSU"), "tiann/KernelSU")
        self.assertIsNone(norm_slug("https://gitlab.com/a/b"))
        self.assertIsNone(norm_slug("https://github.com/topics/xposed"))

    def test_license_class(self):
        self.assertEqual(taxonomy.license_class("MIT"), "permissive")
        self.assertEqual(taxonomy.license_class("GPL-3.0"), "copyleft")
        self.assertEqual(taxonomy.license_class("NOASSERTION"), "unknown")

    def test_validate_rejects_missing_paths(self):
        ok, probs = validate.validate_feature({"id": "x:y", "project": "nobody/none", "code": []})
        self.assertFalse(ok)
        self.assertTrue(any("missing" in p or "clone" in p for p in probs))

    def test_build_module_checks(self):
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
        import build_module
        with tempfile.TemporaryDirectory() as d:
            open(os.path.join(d, "module.prop"), "w").write("id=1bad\nname=x\nversion=1\nversionCode=x\nauthor=a\ndescription=d\n")
            errs = build_module.check(d)
            self.assertTrue(any("id" in e for e in errs))
            self.assertTrue(any("versionCode" in e for e in errs))
            self.assertTrue(any("update-binary" in e for e in errs))


if __name__ == "__main__":
    unittest.main()
