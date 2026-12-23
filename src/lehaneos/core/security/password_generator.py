import secrets
import string


class PasswordGenerator:
    """Generate cryptographically secure temporary account passwords.

     Use secure random character selection to produce passwords
     containing uppercase letters, lowercase letters, digits,
     and special characters.
     """
    @staticmethod
    def generate(size:int = 14) -> str:
        """Generate a cryptographically secure temporary password.

        Create a password containing at least one uppercase letter,
        one lowercase letter, one digit, and one special character.

        Use cryptographically secure random selection and shuffle
        the generated characters before returning the password.

        Args:
            size: Desired password length in characters.
                Defaults to 14 and must be at least 14.

        Returns:
            str: Randomly generated password matching the defined
                length and character composition requirements.

        Raises:
            ValueError: If the requested password length is less than 14.
        """
        if size < 14:
            raise ValueError("Password must be at least 14 characters.")
        uppercase_letters = string.ascii_uppercase
        lowercase_letters = string.ascii_lowercase
        digits = string.digits
        special_characters = "!#&@/%$"

        all_characters = (
            uppercase_letters + lowercase_letters + digits + special_characters
        )

        password = [
            secrets.choice(uppercase_letters),
            secrets.choice(lowercase_letters),
            secrets.choice(digits),
            secrets.choice(special_characters),
        ]

        for _ in range(size - len(password)):
            password.append(secrets.choice(all_characters))

        secrets.SystemRandom().shuffle(password)
        return "".join(password)
