import re

from lehaneos.core.sanitizers.string_sanitizer import StringSanitizer


class AccountIdentityBuilder:
    """Build identity attributes for Active Directory user accounts."""

    def build_username(self, first_name: str, last_name: str) -> str:
        """Generate a normalized username from a user's first and last names.

        Extract the initial of each word in the first name and append
        the last name without spaces.

        Convert the resulting username to lowercase and remove diacritics.

        Args:
            first_name: User's first name, including any additional given names.
            last_name: User's last name.

        Returns:
            str: Generated username containing the first-name initials
                followed by the normalized last name.
        """
        initial_first_name = "".join(re.findall(r"\b\w", first_name)).lower()
        username = initial_first_name + last_name.replace(" ", "").lower()

        return StringSanitizer.remove_diacritics(username)

    def build_display_name(self, first_name: str, last_name: str) -> str:
        """Build a display name from the user's first and last names.

        Apply title capitalization to both names and separate them
        with a single space.

        Args:
            first_name: User's first name.
            last_name: User's last name.

        Returns:
            str: Formatted display name.
        """
        return first_name.title() + " " + last_name.title()

    def build_email(self, email_domain: str, first_name: str, last_name: str) -> str:
        """Generate an email address from the username and email domain.

        Use the account username generation rules to construct
        the local part of the email address.

        Args:
            email_domain: Domain used for the email address.
            first_name: User's first name.
            last_name: User's last name.

        Returns:
            str: Generated email address.
        """
        return self.build_username(first_name, last_name) + "@" + email_domain

    def build_upn(self, domain_name: str, first_name: str, last_name: str) -> str:
        """Generate an Active Directory User Principal Name (UPN).

        Combine the generated username with the specified
        Active Directory domain.

        Args:
            domain_name: Active Directory domain used for the UPN.
            first_name: User's first name.
            last_name: User's last name.

        Returns:
            str: Generated User Principal Name.
        """
        return self.build_username(first_name, last_name) + "@" + domain_name
