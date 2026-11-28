
""" Helpers for data clearning. """
def clean_name(name):
    return name.strip().title()

def is_valid_email(email):
    return '@' in email

