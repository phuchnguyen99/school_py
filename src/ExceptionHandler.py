#
# ExceptionHandler class with callable ready method 
# for future use.
#
class ExceptionHandler():
    def __init__(self):
       pass
    def __call__(self, message):
        return f"errorMessage: {message}"