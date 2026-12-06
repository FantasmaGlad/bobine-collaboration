import json
import sys
import tempfile
import unittest
from pathlib import Path
from xml.dom.minidom import parseString

sys.path.insert(0, str(Path(__file__).resolve().parent))

import charts

MEASURE = {"id": "word-search", "name": "Search for one word", "unit": "ms", "context": "Linux desktop, 3 000 tracks",
           "evidence": "Median of three alternating passes", "before": 40.0, "after": 20.0}


def data(*measures):
    return json.dumps({"before": "Stable 6.0.0", "after": "Canary 7.0.0", "measures": list(measures)})


class Change(unittest.TestCase):
    def test_the_difference_is_computed_and_named(self):
        self.assertEqual(charts.change(40.0, 20.0), "50% lower")
        self.assertEqual(charts.change(196.0, 281.0), "43% higher")
        self.assertEqual(charts.change(17.1, 17.1), "no change")

    def test_a_missing_value_is_written_as_not_measured(self):
        self.assertEqual(charts.change(None, 24.0), "not measured")
        svg = charts.charts(data({**MEASURE, "before": None}))["word-search.svg"]
        self.assertEqual(svg.count("not measured"), 3)
        self.assertEqual(svg.count("<rect"), 2)


class Render(unittest.TestCase):
    def test_both_bars_share_one_scale_and_carry_their_unit(self):
        svg = charts.charts(data(MEASURE))["word-search.svg"]
        widths = [int(rect.getAttribute("width")) for rect in parseString(svg).getElementsByTagName("rect")][1:]
        self.assertEqual(widths, [charts.TRACK, charts.TRACK // 2])
        self.assertIn("40 ms", svg)
        self.assertIn("20 ms", svg)
        self.assertIn("Stable 6.0.0", svg)

    def test_text_is_escaped_and_the_output_is_static(self):
        svg = charts.charts(data({**MEASURE, "name": "<script>alert(1)</script> & co"}))["word-search.svg"]
        document = parseString(svg)
        self.assertFalse(document.getElementsByTagName("script"))
        self.assertNotIn("href", svg)
        self.assertIn("&lt;script&gt;", svg)

    def test_the_same_data_gives_the_same_bytes(self):
        self.assertEqual(charts.charts(data(MEASURE)), charts.charts(data(MEASURE)))


class Refusals(unittest.TestCase):
    def test_bad_data_is_refused(self):
        for wrong in ({**MEASURE, "id": "../etc"}, {**MEASURE, "id": "a/b"}, {**MEASURE, "id": "Word"}, {**MEASURE, "after": -1},
                      {**MEASURE, "after": True}, {**MEASURE, "before": "40"}, {**MEASURE, "unit": ""}, {**MEASURE, "name": "x" * 201}, "text"):
            with self.subTest(wrong=wrong), self.assertRaises(charts.DataError):
                charts.charts(data(wrong))
        for raw in ("{", "[]", json.dumps({"measures": []}), data(MEASURE, MEASURE), json.dumps({"before": "a", "after": "b", "measures": {}})):
            with self.subTest(raw=raw), self.assertRaises(charts.DataError):
                charts.charts(raw)
        with self.assertRaises(charts.DataError):
            charts.charts(data({**MEASURE, "after": float("inf")}))

    def test_the_command_writes_only_under_its_output_directory_and_fails_loudly(self):
        with tempfile.TemporaryDirectory() as work:
            source, out = Path(work) / "data.json", Path(work) / "out"
            source.write_text(data(MEASURE), encoding="utf-8")
            self.assertEqual(charts.main([str(source), str(out)]), 0)
            self.assertEqual([path.name for path in out.iterdir()], ["word-search.svg"])
            source.write_text(data({**MEASURE, "id": "../escape"}), encoding="utf-8")
            self.assertEqual(charts.main([str(source), str(out)]), 1)
            self.assertEqual(charts.main([str(Path(work) / "absent.json"), str(out)]), 1)
            self.assertEqual(charts.main([]), 2)
            self.assertEqual(sorted(path.name for path in Path(work).iterdir()), ["data.json", "out"])


if __name__ == "__main__":
    unittest.main()
