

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
