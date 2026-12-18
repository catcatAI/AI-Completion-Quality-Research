"""Minimal fixed-cell TSR grid parser prototype (ASCII-only, no UI semantics)."""
from dataclasses import dataclass
import re


@dataclass(frozen=True)
class Rect:
    x: int
    y: int
    width: int
    height: int
    label: str


class TSRParseError(ValueError):
    pass


HEADER = re.compile(r"^TSR-F0 width=(\d+) height=(\d+)$")
ALLOWED = set(".+-|ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_:")


def parse(source: str) -> tuple[int, int, list[str], list[Rect]]:
    lines = source.splitlines()
    if not lines:
        raise TSRParseError("empty input")
    match = HEADER.fullmatch(lines[0])
    if not match:
        raise TSRParseError("missing or invalid TSR-F0 header")
    width, height = map(int, match.groups())
    if width <= 0 or height <= 0:
        raise TSRParseError("canvas dimensions must be positive")
    rows = lines[1:]
    if len(rows) != height:
        raise TSRParseError(f"row count mismatch: expected {height}, got {len(rows)}")
    for y, row in enumerate(rows):
        if len(row) != width:
            raise TSRParseError(f"row {y} width mismatch: expected {width}, got {len(row)}")
        bad = sorted(set(row) - ALLOWED)
        if bad:
            raise TSRParseError(
                f"row {y} contains unsupported character(s): {''.join(bad)}"
            )

    rects = []
    used_corners = set()
    used_border = set()
    used_content = set()
    pluses = {
        (x, y)
        for y, row in enumerate(rows)
        for x, char in enumerate(row)
        if char == "+"
    }

    for x1, y1 in sorted(pluses, key=lambda point: (point[1], point[0])):
        candidates = []
        for x2 in range(x1 + 2, width):
            if rows[y1][x2] != "+":
                continue
            if any(rows[y1][x] != "-" for x in range(x1 + 1, x2)):
                continue
            for y2 in range(y1 + 2, height):
                if rows[y2][x1] != "+" or rows[y2][x2] != "+":
                    continue
                if any(
                    rows[y][x1] != "|" or rows[y][x2] != "|"
                    for y in range(y1 + 1, y2)
                ):
                    continue
                if any(rows[y2][x] != "-" for x in range(x1 + 1, x2)):
                    continue
                candidates.append((x2, y2))

        if len(candidates) > 1:
            raise TSRParseError(f"ambiguous rectangle beginning at ({x1},{y1})")
        if len(candidates) == 1:
            x2, y2 = candidates[0]
            corners = {(x1, y1), (x2, y1), (x1, y2), (x2, y2)}
            if corners & used_corners:
                raise TSRParseError("rectangle corner reused by another rectangle")
            interior = [row[x1 + 1:x2] for row in rows[y1 + 1:y2]]
            if any(any(char in "+-|" for char in line) for line in interior):
                raise TSRParseError(
                    "nested or overlapping frames are unsupported in TSR-F0"
                )

            used_corners |= corners
            used_border |= corners
            used_border |= {(x, y1) for x in range(x1 + 1, x2)}
            used_border |= {(x, y2) for x in range(x1 + 1, x2)}
            used_border |= {(x1, y) for y in range(y1 + 1, y2)}
            used_border |= {(x2, y) for y in range(y1 + 1, y2)}

            label_rows = []
            for y in range(y1 + 1, y2):
                text = rows[y][x1 + 1:x2]
                used_content |= {
                    (x, y)
                    for x in range(x1 + 1, x2)
                    if rows[y][x] != "."
                }
                label_rows.append(text.rstrip(".").replace(".", " ").strip())
            label = " ".join(part for part in label_rows if part)
            rects.append(Rect(x1, y1, x2 - x1 + 1, y2 - y1 + 1, label))

    if pluses - used_corners:
        x, y = sorted(pluses - used_corners, key=lambda point: (point[1], point[0]))[0]
        raise TSRParseError(f"unmatched or open corner at ({x},{y})")

    border_chars = {
        (x, y)
        for y, row in enumerate(rows)
        for x, char in enumerate(row)
        if char in "+-|"
    }
    if border_chars - used_border:
        x, y = sorted(
            border_chars - used_border, key=lambda point: (point[1], point[0])
        )[0]
        raise TSRParseError(f"orphan border symbol at ({x},{y})")
    if not rects:
        raise TSRParseError("no closed rectangular frame found")

    text_cells = {
        (x, y)
        for y, row in enumerate(rows)
        for x, char in enumerate(row)
        if char not in ".+-|"
    }
    if text_cells - used_content:
        x, y = sorted(text_cells - used_content, key=lambda point: (point[1], point[0]))[0]
        raise TSRParseError(f"orphan text outside a rectangle at ({x},{y})")

    return width, height, rows, sorted(rects, key=lambda rect: (rect.y, rect.x))


def render(width: int, height: int, rects: list[Rect]) -> list[str]:
    if width <= 0 or height <= 0:
        raise TSRParseError("canvas dimensions must be positive")
    grid = [["." for _ in range(width)] for _ in range(height)]

    for rect in rects:
        if rect.width < 3 or rect.height < 3:
            raise TSRParseError("rectangle must be at least 3x3")
        if (
            rect.x < 0
            or rect.y < 0
            or rect.x + rect.width > width
            or rect.y + rect.height > height
        ):
            raise TSRParseError(f"rectangle out of bounds: {rect}")

        right = rect.x + rect.width - 1
        bottom = rect.y + rect.height - 1
        points = {}
        for x in range(rect.x + 1, right):
            points[(x, rect.y)] = points[(x, bottom)] = "-"
        for y in range(rect.y + 1, bottom):
            points[(rect.x, y)] = points[(right, y)] = "|"
        for point in [
            (rect.x, rect.y),
            (right, rect.y),
            (rect.x, bottom),
            (right, bottom),
        ]:
            points[point] = "+"

        label = rect.label.replace(" ", "_")
        if len(label) > rect.width - 2:
            raise TSRParseError("label does not fit inside rectangle")
        start = rect.x + 1 + ((rect.width - 2 - len(label)) // 2)
        for index, char in enumerate(label):
            points[(start + index, rect.y + 1)] = char

        for (x, y), char in points.items():
            old = grid[y][x]
            if old != "." and old != char:
                raise TSRParseError(f"cell collision at ({x},{y})")
            if old == char and char in "+-|":
                raise TSRParseError(f"overlapping border at ({x},{y})")
            grid[y][x] = char

    return ["".join(row) for row in grid]
