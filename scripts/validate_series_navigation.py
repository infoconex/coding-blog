"""Verify that the rendered series panels have matching content and links."""
import argparse
from html.parser import HTMLParser
from pathlib import Path


class SeriesPanels(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.panels = []
        self.panel = None
        self.anchor = None
        self.aside_depth = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "aside":
            if self.panel is not None:
                self.aside_depth += 1
            elif "series-panel" in attrs.get("class", "").split():
                self.panel = {"heading": attrs.get("aria-labelledby"), "text": [],
                              "links": [], "nav": [], "heading_ids": []}
                self.aside_depth = 1
        if self.panel is None:
            return
        if tag == "h2":
            self.panel["heading_ids"].append(attrs.get("id"))
        if tag == "nav":
            self.panel["nav"].append(attrs.get("aria-label"))
        if tag == "a":
            self.anchor = [attrs.get("href"), []]

    def handle_data(self, data):
        if self.panel is not None:
            if data.strip():
                self.panel["text"].append(" ".join(data.split()))
                if self.anchor is not None:
                    self.anchor[1].append(" ".join(data.split()))

    def handle_endtag(self, tag):
        if self.panel is None:
            return
        if tag == "a" and self.anchor is not None:
            self.panel["links"].append(self.anchor)
            self.anchor = None
        if tag == "aside":
            self.aside_depth -= 1
            if self.aside_depth == 0:
                self.panels.append(self.panel)
                self.panel = None


def validate(site_dir):
    errors = []
    count = 0
    coverage = set()
    for path in sorted((site_dir / "post").rglob("*.html")):
        parser = SeriesPanels()
        parser.feed(path.read_text(encoding="utf-8"))
        parser.close()
        panels = parser.panels
        if not panels:
            continue
        count += 1
        if len(panels) != 2:
            errors.append(f"{path}: expected two series panels, got {len(panels)}")
            continue
        before, after = panels
        for panel, position, heading in (
            (before, "before", "series-heading"),
            (after, "after", "series-footer-heading"),
        ):
            if panel["heading"] != heading or panel["heading_ids"] != [heading]:
                errors.append(f"{path}: invalid {position} heading reference")
            if panel["nav"] != [f"Series navigation {position} article"]:
                errors.append(f"{path}: missing or invalid {position} navigation label")
        if before["text"] != after["text"] or before["links"] != after["links"]:
            errors.append(f"{path}: header and footer series content or links differ")
        labels = [link[1][0] for link in before["links"] if link[1]]
        if labels.count("Series overview") != 1:
            errors.append(f"{path}: expected exactly one series overview link")
        previous = [label for label in labels if label.startswith("← Previous ")]
        following = [label for label in labels if label.startswith("Next ")]
        if len(previous) > 1 or len(following) > 1:
            errors.append(f"{path}: duplicate neighboring article links")
        if not previous and not following:
            position = "only"
        elif not previous:
            position = "first"
        elif not following:
            position = "last"
        else:
            position = "middle"
        collection = "Explore the series" in before["text"]
        kind = "article" if collection else "part"
        if previous and previous != [f"← Previous {kind}"]:
            errors.append(f"{path}: incorrect previous label")
        if following and following != [f"Next {kind} →"]:
            errors.append(f"{path}: incorrect next label")
        parts = [item for item in before["text"] if item.startswith("Part ")]
        if collection and parts or not collection and len(parts) != 1:
            errors.append(f"{path}: incorrect part numbering")
        coverage.add(("collection" if collection else "sequential", position))
    expected = {(kind, position) for kind in ("collection", "sequential")
                for position in ("first", "middle", "last")}
    missing = expected - coverage
    if missing:
        errors.append(f"Missing rendered navigation coverage: {sorted(missing)}")
    return count, errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--site-dir", type=Path, default=Path("_site"))
    args = parser.parse_args()
    count, errors = validate(args.site_dir)
    for error in errors:
        print(error)
    print(f"Checked {count} rendered series articles; {len(errors)} error(s).")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
