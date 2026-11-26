import re
import unicodedata

class StringSanitizer:
    @staticmethod
    def remove_diacritics(value: str) -> str:
        """
        Removes diacritical marks from a value.
        Args:
             value(str): value to sanitize
        Returns:
            Sanitized value without accented characters.
        """
        normalized = unicodedata.normalize("NFD", value)
        return "".join(c for c in normalized if unicodedata.category(c) != "Mn")

    @staticmethod
    def to_identifier(value: str) -> str:

        identifier = StringSanitizer.remove_diacritics(value)
        identifier = identifier.upper().strip()
        identifier = re.sub(r"\s+", "_", identifier)
        identifier = re.sub(r"[^A-Z0-9_]", "", identifier)

        return identifier