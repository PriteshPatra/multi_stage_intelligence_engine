class ValidationError(Exception):
    pass


MAX_TEXT_LENGTH = 10000


def validate_input(text):
    if text is None:
        raise ValidationError("Input text cannot be None")

    if not isinstance(text, str):
        raise ValidationError("Input must be a string")

    if len(text) > MAX_TEXT_LENGTH:
        raise ValidationError(
            f"Input text exceeds maximum length of {MAX_TEXT_LENGTH}"
        )
