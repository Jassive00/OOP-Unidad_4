# Custom Exception
# We create a custom exception for when the user's
# age is below the minimum allowed age.
class AgeTooSmallError(Exception):
    """Exception raised when the input age is below the allowed threshold"""

    # The constructor receives the user's age and sets
    # 18 as the default minimum age.
    def __init__(self, age, threshold=18):

        # We store the age entered by the user.
        self.age = age

        # We store the minimum age allowed.
        self.threshold = threshold

        # We create an error message that includes
        # the user's age and the minimum age allowed.
        message = f"Age {age} is below the allowed threshold of {threshold}"

        # We pass the message to the parent Exception class
        # so it can be displayed when the error is caught.
        super().__init__(message)


# NEW: second custom exception
# We create another custom exception for when
# the user's age exceeds the maximum allowed age.
class AgeTooLargeError(Exception):
    """Exception raised when the input age is above the allowed maximum"""

    # The constructor receives the user's age and sets
    # 120 as the default maximum age.
    def __init__(self, age, threshold=120):

        # We store the age entered by the user.
        self.age = age

        # We store the maximum age allowed.
        self.threshold = threshold

        # We create an error message to let the user know
        # that the entered age exceeds the allowed limit.
        message = f"Age {age} is above the allowed maximum of {threshold}"

        # We use super() to pass the error message
        # to the constructor of the parent Exception class.
        super().__init__(message)


# We create a function to check if the user's age
# is within the allowed range.
def check_age(age):
    """Check if the age meets the minimum and maximum requirements"""

    # We check if the user's age is below 18.
    if age < 18:

        # If the age is below the minimum, we use raise
        # to trigger the first custom exception.
        raise AgeTooSmallError(age)

    # NEW: we check if the user's age is above 120.
    if age > 120:

        # If the age exceeds the maximum, we trigger
        # the second custom exception.
        raise AgeTooLargeError(age)

    # If no exception is raised, the age is valid
    # and access is granted.
    print("Acces granted")


# Example usage
# We use the try block to contain the instructions
# that could cause an error during execution.
try:

    # We ask the user to enter their age using input().
    # The int() function converts the input into an integer.
    # If the input cannot be converted, a ValueError is raised.
    age = int(input("Enter your age: "))

    # We call the check_age() function to verify
    # whether the entered age is valid.
    check_age(age)


# NEW: handles invalid input
# This block catches the error that occurs when the user
# enters letters, decimal numbers, or other invalid values.
except ValueError:

    # We display a message asking the user
    # to enter a valid integer.
    print("Invalid input: please enter an integer.")


# This block catches the first custom exception
# when the user's age is below 18.
except AgeTooSmallError as err:

    # The variable err stores the caught exception
    # and allows us to display its error message.
    print(f"Custom exception caught: {err}")


# NEW: catches the second custom exception
# when the user's age is above 120.
except AgeTooLargeError as err:

    # We display the corresponding error message
    # when the age exceeds the maximum allowed.
    print(f"Custom exception caught: {err}")


# NEW: the finally block runs whether
# an exception occurs or not.
finally:

    # We display a message to let the user know
    # that the program has finished processing.
    print("Code processing finished!")