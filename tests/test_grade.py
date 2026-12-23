import unittest
from pathlib import Path
import sys
import numpy as np
from filmprofiles.adaptation import creative_grade
from filmprofiles.lut import identity

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from bake import LOOKS, PLAIN_SHARE, PLAIN_TIMING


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


class PlainLookTests(unittest.TestCase):
    def test_plain_looks_share_one_rule_and_have_no_creative_grade(self):
        for look in (x for x in LOOKS if "stock" not in x):
            self.assertEqual((look["identity_share"], look["timing_strength"]), (PLAIN_SHARE, PLAIN_TIMING))
            # Infrared Color's fade is a black-point correction.
            self.assertLessEqual(set(look.get("grade", {})), {"fade"} if look["id"] == "infraredcolor" else set())


if __name__ == "__main__":
    unittest.main()
