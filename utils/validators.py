import re
def validate_name(value): return bool(value and 3<=len(value.strip())<=160 and any(ch.isalpha() for ch in value))
def validate_phone(value): return bool(value and 9<=len(re.sub(r"\D","",value))<=15 and re.fullmatch(r"[+0-9()\-\s]+",value.strip()))
def valid_positive_int(value,allow_zero=False):
    try:
        n=int((value or "").strip()); return n if n>=(0 if allow_zero else 1) else None
    except (ValueError,AttributeError): return None
def valid_price(value):
    try:
        n=float((value or "").replace(" ","").replace(",",".")); return n if 0<n<1_000_000_000 else None
    except (ValueError,AttributeError): return None
