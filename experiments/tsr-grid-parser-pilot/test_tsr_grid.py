import unittest

from tsr_grid import Rect, TSRParseError, parse, render


class ParserTests(unittest.TestCase):
    def test_one_rectangle(self):
        source = (
            "TSR-F0 width=12 height=5\n"
            "............\n"
            ".+--------+.\n"
            ".|PANEL...|.\n"
            ".+--------+.\n"
            "............"
        )
        width, height, _rows, rects = parse(source)
        self.assertEqual((width, height), (12, 5))
        self.assertEqual(rects, [Rect(1, 1, 10, 3, "PANEL")])

    def test_two_separate_rectangles(self):
        expected = [Rect(1, 1, 8, 3, "LEFT"), Rect(13, 1, 8, 3, "RIGHT")]
        rows = render(22, 5, expected)
        source = "TSR-F0 width=22 height=5\n" + "\n".join(rows)
        _width, _height, _rows, rects = parse(source)
        actual = [(r.x, r.y, r.width, r.height, r.label) for r in rects]
        wanted = [(r.x, r.y, r.width, r.height, r.label) for r in expected]
        self.assertEqual(actual, wanted)

    def test_round_trip(self):
        rects = [Rect(1, 1, 10, 3, "PANEL"), Rect(14, 1, 8, 3, "MENU")]
        rows = render(24, 5, rects)
        source = "TSR-F0 width=24 height=5\n" + "\n".join(rows)
        _width, _height, _rows, parsed = parse(source)
        actual = [(r.x, r.y, r.width, r.height) for r in parsed]
        wanted = [(r.x, r.y, r.width, r.height) for r in rects]
        self.assertEqual(actual, wanted)

    def test_reject_wrong_row_width(self):
        with self.assertRaisesRegex(TSRParseError, "width mismatch"):
            parse("TSR-F0 width=5 height=1\n....")

    def test_reject_wrong_row_count(self):
        with self.assertRaisesRegex(TSRParseError, "row count mismatch"):
            parse("TSR-F0 width=5 height=2\n.....")

    def test_reject_unicode(self):
        with self.assertRaisesRegex(TSRParseError, "unsupported character"):
            parse("TSR-F0 width=5 height=1\n中....")

    def test_reject_open_frame(self):
        source = (
            "TSR-F0 width=10 height=3\n"
            "..........\n"
            ".+------+ .\n"
            ".|TITLE..."
        )
        header, *rows = source.split("\n")
        rows = [row.replace(" ", "") for row in rows]
        source = "\n".join([header, *rows])
        with self.assertRaisesRegex(TSRParseError, "unmatched or open corner"):
            parse(source)

    def test_reject_nested_frame(self):
        rows = render(
            16, 8, [Rect(1, 1, 14, 6, "OUTER"), Rect(4, 3, 8, 3, "INNER")]
        )
        source = "TSR-F0 width=16 height=8\n" + "\n".join(rows)
        with self.assertRaisesRegex(TSRParseError, "nested or overlapping"):
            parse(source)

    def test_reject_orphan_text(self):
        source = (
            "TSR-F0 width=12 height=5\n"
            "..OUTSIDE...\n"
            ".+--------+.\n"
            ".|PANEL...|.\n"
            ".+--------+.\n"
            "............"
        )
        with self.assertRaisesRegex(TSRParseError, "orphan text outside"):
            parse(source)

    def test_reject_orphan_border(self):
        source = (
            "TSR-F0 width=12 height=5\n"
            "............\n"
            ".+--------+.\n"
            ".|PANEL...|.\n"
            ".+--------+.\n"
            "...|........"
        )
        with self.assertRaisesRegex(TSRParseError, "orphan border symbol"):
            parse(source)

    def test_reject_out_of_bounds_render(self):
        with self.assertRaisesRegex(TSRParseError, "out of bounds"):
            render(8, 5, [Rect(1, 1, 10, 3, "X")])

    def test_reject_label_overflow(self):
        with self.assertRaisesRegex(TSRParseError, "does not fit"):
            render(8, 5, [Rect(1, 1, 6, 3, "TOO_LONG")])


if __name__ == "__main__":
    unittest.main(verbosity=2)
