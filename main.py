"""A toddler opens negotiations."""

LINE = (
    "One more story, then bed, but the long one where the bear "
    "stays up all night, so I can learn exactly what not to do."
)


def deliver() -> None:
    assert len(LINE) <= 120
    import pathlib

    out = pathlib.Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    deliver()
