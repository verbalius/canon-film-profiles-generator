import unittest
from pathlib import Path
import sys
import numpy as np
from filmprofiles.adaptation import creative_grade
from filmprofiles.lut import identity

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from bake import LOOKS, NATIVE_RECEIPTS


class CreativeGradeTests(unittest.TestCase):
    def test_strong_grade_does_not_clip_saturated_colours(self):
        grade = {"saturation": 1.4, "highlights": [0.008, 0.03], "shadows": [0.004, 0.012]}
        out = creative_grade(identity(17) * .9 + .05, grade)
        self.assertGreater(out.min(), 0)
        self.assertLess(out.max(), 1)

    def test_empty_grade_leaves_moderate_colours_unchanged(self):
        colours = identity(9) * .3 + .35
        np.testing.assert_allclose(creative_grade(colours, {}), colours, atol=1e-6)

    def test_grade_keeps_neutrals_neutral_without_tints(self):
        gray = np.repeat(np.linspace(0, 1, 257)[:, None], 3, axis=1)
        out = creative_grade(gray, {"midtones": .9, "saturation": 1.3, "fade": -.1})
        self.assertLess(np.ptp(out, axis=-1).max(), 1e-6)
        self.assertGreaterEqual(np.diff(out.mean(-1)).min(), 0)


class ReceiptTests(unittest.TestCase):
    def test_every_natively_checked_look_keeps_its_receipt_on_a_rebake(self):
        checked = {x["id"] for x in LOOKS if x.get("native_canon_validated") is not False}
        self.assertEqual(checked, set(NATIVE_RECEIPTS))


if __name__ == "__main__":
    unittest.main()
