import re
import unicodedata

class StringSanitizer:
    """Provide string normalization utilities for application identifiers.

    Remove Unicode diacritics and generate uppercase identifiers
    compatible with the naming conventions used by LehanEOS.
    """
    @staticmethod
    def remove_diacritics(value: str) -> str:
        """Remove Unicode diacritical marks from a string.

        Normalize the input using Unicode NFD decomposition and
        remove characters classified as nonspacing marks.

        Args:
            value: Input string to normalize.

        Returns:
            str: String with decomposable diacritical marks removed.
        """
        normalized = unicodedata.normalize("NFD", value)
        return "".join(c for c in normalized if unicodedata.category(c) != "Mn")

    @staticmethod
    def to_identifier(value: str) -> str:
        """Convert a string into an uppercase application identifier.

        Remove diacritics, trim surrounding whitespace, replace
        whitespace sequences with underscores, and remove characters
        other than uppercase ASCII letters, digits, and underscores.

        Args:
            value: Input string to convert into an identifier.

        Returns:
            str: Normalized identifier, which may be empty if no
                permitted characters remain.
        """
        identifier = StringSanitizer.remove_diacritics(value)
        identifier = identifier.upper().strip()
        identifier = re.sub(r"\s+", "_", identifier)
        identifier = re.sub(r"[^A-Z0-9_]", "", identifier)

        return identifier