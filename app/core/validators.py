import re

# Password Validator
# =======================================

def validate_password(password: str) -> str:
    """
    Validate user password.

    Rules:
    - At least 8 characters
    - At least one uppercase letter
    - At least one lowercase letter
    - At least one digit
    - At least one special character
    """

    if len(password) < 8:
        raise ValueError(
            "Password must contain at least 8 characters."
        )

    if not re.search(r"[A-Z]", password):
        raise ValueError(
            "Password must contain at least one uppercase letter."
        )

    if not re.search(r"[a-z]", password):
        raise ValueError(
            "Password must contain at least one lowercase letter."
        )

    if not re.search(r"\d", password):
        raise ValueError(
            "Password must contain at least one digit."
        ) #شامل عدد باشد

    if not re.search(r"[!@#$%^&*()_+\-=\[\]{};':\"\\|,.<>/?]", password):
        raise ValueError(
            "Password must contain at least one special character."
        )

    return password


# Phone Number Validator
# =============================================

def validate_phone_number(phone_number: str) -> str:
   
    phone_number = normalize_phone_number(phone_number)

    pattern = r"^09\d{9}$"

    if not re.fullmatch(pattern, phone_number):
        raise ValueError(
            "Invalid phone number."
        )

    return phone_number


# Phone Number Normalizer
# ===============================================

def normalize_phone_number(phone_number: str) -> str:
    """
    Convert every accepted format into:

        09123456789
    """

    phone_number = phone_number.strip() #فاصله اول و اخر حذف میشه

    phone_number = phone_number.replace(" ", "") #همه فاصله ها حذف میشه

    phone_number = phone_number.replace("-", "") #خط تیره ها حذف میشه

    if phone_number.startswith("+98"):
        phone_number = "0" + phone_number[3:] #اگر شماره تلفن با پیش شماره شروع شد از چهارمین جایگاه به علاوه اضافه کردن صفر به اولش اون رو برمیگردونه

    elif phone_number.startswith("98"):
        phone_number = "0" + phone_number[2:]

    return phone_number