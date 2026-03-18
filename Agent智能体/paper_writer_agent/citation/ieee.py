from __future__ import annotations


class IEEECitationFormatter:
    def __init__(self):
        self._indices: dict[str, int] = {}

    def reset(self) -> None:
        self._indices.clear()

    def register(self, citation_key: str) -> int:
        if citation_key not in self._indices:
            self._indices[citation_key] = len(self._indices) + 1
        return self._indices[citation_key]

    def format_in_text(self, citation_keys: list[str]) -> str:
        unique_keys: list[str] = []
        for key in citation_keys:
            if key and key not in unique_keys:
                unique_keys.append(key)
        if not unique_keys:
            return ""
        markers = [f"[{self.register(key)}]" for key in unique_keys]
        return " ".join(markers)

    def format_reference(self, entry: dict) -> str:
        index = entry.get("index")
        prefix = f"[{index}] " if index else ""
        authors = entry.get("authors") or ["Unknown"]
        if isinstance(authors, str):
            author_str = authors
        else:
            author_str = ", ".join(authors)
        title = entry.get("title", "Untitled")
        year = entry.get("year", "n.d.")
        return f'{prefix}{author_str}, "{title}," {year}.'

    def ordered_keys(self) -> list[tuple[str, int]]:
        return sorted(self._indices.items(), key=lambda item: item[1])
