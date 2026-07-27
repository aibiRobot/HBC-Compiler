class ValidationMessage:

    def __init__(self, level, message):

        self.level = level

        self.message = message


class ValidationResult:

    def __init__(self):

        self.messages = []

    def add(self, level, message):

        self.messages.append(ValidationMessage(level, message))

    def has_error(self):

        for msg in self.messages:

            if msg.level == "ERROR":

                return True

        return False
