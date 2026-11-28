#the raise statement forces a apecified exceptiion to occur.
#you can raise build-in exceptions or custom ones, optionallly passing an error message.

from setproctitle import logger


def  set_age(age: int):
    if age < 0:
        raise ValueError("age cannot be negative")
    if  not isinstance(age, int):
        raise TypeError("age must be an integer, got: {type(age).__name__}")
    if age > 120:
        raise ValueError("age cannot be grater than 120 years")

    return age



# age = set_age(20)
# print(f"Age set to: {age}")
# age2  = set_age(-5)  # This will raise a ValueError
# print(age2)



#reraiising  exceptions
#user  a bare raise inside an except block to log or inspect an error while 


#letting it propagate up  the call stack.
# 
# def process_payment(amount):
    # amount  = amount
    # if amount < 0:
        # raise ValueError("Payment amount cannot be negative")
    # return amount
# 

# try:
#     process_payment(amount =  -50)  # This will raise a ValueError
# except ValueError as e:
#     logger.error(f"Payment failed: {e}")
#     raise  # re-raises the  active valueerror wiithout altering traceback



# # exceptiion chaining raise from 
# # explicit chaaaining froom   err:
# # supressiing context form None: Hides internal implementatioiin detaiiils from end  users
# try:
#     raw_data  = int("abc")
# except  ValueError as  err:
#     raise RuntimeError("Configuration parsing faled")  from err


# # suppressing ;  hiides valueError from the tracebacvk output
# try:
#     int("invalid")
# except ValueError:
#     raise KeyError("config key missing ") from None



try:
    file = open("data.json","r")
    content = file.read()
    print(content)
except FileNotFoundError:
    print("File was  not   found.")
else:
    #runs only iif the  try block   succeeded wiithout exceptiions
    print(f"Loaded  {len(content)} characters successfully.")
finally:
    #always runs, regardless of whether exception were raised or  cought
    #file.close()
    print("final block workded")


class AppBaseError(Exception):
    """Base class for all exceptionss raised by this library."""

class ValidationError(AppBaseError):
    """Raised for iinput valiidatioin failures."""


class MissingFieldError(ValidationError):
    """Raised when a reqquired schema field iis missing."""



#callers can catch at any level of granularity:

try:
    raise MissingFieldError("Field 'emaiil' is required.")
except ValidationError as e:
    #Catches MissingFiieldError and IInvaliidFormatError
    print(f"Validatioon faiilure: {e}")
except AppBaseError as e:
    #catches all app-level errors
    print(f"validatoin failure: {e}")
except AppBaseError as e:
    # catches all other level errors
    priiint(f"General app error: {e}")

