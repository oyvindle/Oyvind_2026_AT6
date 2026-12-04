
from validator import UserInputValidator

validator1 = UserInputValidator()
validator2 = UserInputValidator()


print(validator1.validate_postivie_integers(["-1", "-2", "-3", "-4", "10", "11", "12", "13", "a", "b", "c"]))

print(validator2.validate_postivie_integers(["hello", "world","1312", "-30","positive_integer","2000"]))
