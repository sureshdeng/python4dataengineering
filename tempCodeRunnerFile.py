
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


