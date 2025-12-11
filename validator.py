import re
from common import COMMON

def validate_password(p):
    reasons = []

    if len(p) < 8:
        reasons.append("Uzunligi kamida 8 bo'lishi kerak")

    types = sum([
        any(c.islower() for c in p),
        any(c.isupper() for c in p),
        any(c.isdigit() for c in p),
        any(not c.isalnum() for c in p)
    ])
    if types < 3:
        reasons.append("Kamida 3 turdagi belgi bo'lishi kerak (katta, kichik, raqam, maxsus)")

    if p.lower() in COMMON:
        reasons.append("Juda ommabop parol — ruxsat etilmaydi")

    return (len(reasons) == 0, reasons)


