# One line: a grandpa's text to the family.
# The joke is the report card of a long life -- fence fixed,
# warranty outlived -- undercut by the glasses lost on his
# own head, which he half-suspects even as he types.
import os

LINE = (
    "Your grandma says hello. Fixed the fence, outlived the "
    "warranty, and lost my glasses again. They're on my "
    "head, aren't they. Love, Grandpa"
)


def write_entry():
    # MAKEFUN_OUTPUT_DIR is where the grader collects entry.txt.
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    assert len(LINE) <= 200, "line must fit the 200-char gate"
    assert "\n" not in LINE, "one line means one line"
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    # The gate caps the line at 200 characters; this one is 138.
    os.chmod(target, 0o644)


if __name__ == "__main__":
    write_entry()
