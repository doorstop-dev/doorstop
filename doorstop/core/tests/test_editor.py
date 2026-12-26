# SPDX-License-Identifier: LGPL-3.0-only

"""Unit tests for the doorstop.core.editor module."""

import unittest
from pathlib import Path
from unittest.mock import patch

from doorstop.core import editor


class TestEditTmpContent(unittest.TestCase):
    """Unit tests for editing text in a temporary file."""

    def test_utf8(self):
        """Verify the temporary file is written and read as UTF-8 on any system."""

        def add_text(path, tool=None):  # pylint: disable=unused-argument
            file = Path(path)
            self.assertEqual("要求 ✓", file.read_text(encoding="utf-8"))
            file.write_text("要求 ✓ 犬 é", encoding="utf-8")

        with patch("doorstop.core.editor.edit", side_effect=add_text):
            edited = editor.edit_tmp_content(title="REQ1", original_content="要求 ✓")

        self.assertEqual("要求 ✓ 犬 é", edited)
