"""
Check the Inertia entry point and the public translation catalogs.
"""

import json
import re
from pathlib import Path
from unittest.mock import patch
from orionis.test import TestCase
from config.inertia import BootstrapInertia

_ROOT = Path(__file__).resolve().parents[1]


def _messages(group: dict) -> dict:
    """
    Map each translation key to its named placeholders.

    Parameters
    ----------
    group : dict
        Public translations for one locale or a nested message group.

    Returns
    -------
    dict
        Preserve the key hierarchy and ignore the order of placeholders.
    """
    return {
        key: _messages(value)
        if isinstance(value, dict)
        else set(re.findall(r":\w+", value))
        for key, value in group.items()
    }


class TestInertia(TestCase):
    """
    Verify the starter defaults independently of the local environment.
    """

    def testInertiaDefaults(self) -> None:
        """
        Check the browser entry and private manifest used by the starter.

        Returns
        -------
        None
            Match the default files to the SSR build and the public UI group.
        """
        with patch("config.inertia.Env.get", side_effect={}.get):
            settings = BootstrapInertia()

        package = json.loads((_ROOT / "package.json").read_text(encoding="utf-8"))
        self.assertTrue((_ROOT / settings.entry).is_file())
        self.assertIn(settings.entry, package["scripts"]["build:ssr"].split())
        view = _ROOT / "resources" / "views" / f"{settings.root_view}.html"
        self.assertTrue(view.is_file())
        self.assertEqual(settings.manifest, "storage/inertia/client/manifest.json")
        self.assertTrue(settings.encrypt_history)
        self.assertTrue(settings.translations)
        self.assertEqual(tuple(settings.translation_groups), ("ui",))

    def testPublicTranslations(self) -> None:
        """
        Keep English and Spanish messages usable by the same components.

        Returns
        -------
        None
            Require matching keys and interpolation parameters in both locales.
        """
        languages = _ROOT / "resources" / "lang"
        en = json.loads((languages / "en" / "ui.json").read_text(encoding="utf-8"))
        es = json.loads((languages / "es" / "ui.json").read_text(encoding="utf-8"))
        self.assertEqual(_messages(en), _messages(es))
