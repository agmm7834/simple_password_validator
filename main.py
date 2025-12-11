# main.py
from validator import validate_password

if __name__ == "__main__":
    pw = input("Parol kiriting: ")
    ok, reasons = validate_password(pw)

    print("\nNatija:")
    print("Yaroqli:" , ok)
    if reasons:
        print("Sabablar:")
        for r in reasons:
            print(" -", r)


