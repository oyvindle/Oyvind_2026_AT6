

class UserInputValidator:

    def validate_postivie_integers(self, values):

        result = []

        for value in values:
            if value.isdigit() > 0:
                result.append(int(value))
        self.display_message()
        return result

    
    def display_message(self):
        print("Validated succesfully.")


validator = UserInputValidator()

print(validator.validate_postivie_integers(["1", "5", "-3", "hello"]))