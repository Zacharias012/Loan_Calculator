import math
import argparse

# Parser für Kommandozeilenargumente
parser = argparse.ArgumentParser()
parser.add_argument("--type", help="Type of payment")
parser.add_argument("--principal", type=float, help="Loan principal")
parser.add_argument("--payment", type=float, help="Monthly payment")
parser.add_argument("--periods", type=int, help="Number of months")
parser.add_argument("--interest", type=float, help="Loan interest in percent (required)")

args = parser.parse_args()

# Werte zu Variablen zuweisen
loan_type = args.type
principal = args.principal
payment = args.payment
periods = args.periods
interest = args.interest

# Überprüfung auf ungültige Parameter
params = [loan_type, principal, payment, periods, interest]
# Parameterprüfung
if loan_type not in ["annuity", "diff"] or interest is None:
    print("Incorrect parameters")
    exit()

if any(x is not None and x < 0 for x in [principal, payment, periods, interest]):
    print("Incorrect parameters")
    exit()

if loan_type == "diff" and payment is not None:
    print("Incorrect parameters")
    exit()

# Bei annuity darf genau **ein Wert** von principal/payment/periods fehlen
if loan_type == "annuity":
    missing = sum(x is None for x in [principal, payment, periods])
    if missing != 1:
        print("Incorrect parameters")
        exit()

# Bei diff müssen principal, periods und interest angegeben sein
if loan_type == "diff":
    if principal is None or periods is None or interest is None:
        print("Incorrect parameters")
        exit()

i = interest / 100 / 12  # Nominal monthly interest rate

# DIFFEREZIERTE ZAHLUNGEN
if loan_type == "diff":
    total_payment = 0
    for m in range(1, periods + 1):
        Dm = math.ceil(principal / periods + i * (principal - (principal * (m - 1) / periods)))
        total_payment += Dm
        print(f"Month {m}: payment is {Dm}")
    overpayment = int(total_payment - principal)
    print(f"\nOverpayment = {overpayment}")

# ANNUITÄTSZAHLUNGEN
elif loan_type == "annuity":
    # Fehlende monatliche Zahlung
    if payment is None:
        payment = math.ceil(principal * (i * (1 + i) ** periods) / ((1 + i) ** periods - 1))
        print(f"Your annuity payment = {payment}!")
        overpayment = int(payment * periods - principal)
        print(f"Overpayment = {overpayment}")
    # Fehlender Kreditbetrag
    elif principal is None:
        principal = math.floor(payment / ((i * (1 + i) ** periods) / ((1 + i) ** periods - 1)))
        print(f"Your loan principal = {principal}!")
        overpayment = int(payment * periods - principal)
        print(f"Overpayment = {overpayment}")
    # Fehlende Anzahl Monate
    elif periods is None:
        periods = math.ceil(math.log(payment / (payment - i * principal), 1 + i))
        years = periods // 12
        months = periods % 12
        result = "It will take "
        if years > 0:
            result += f"{years} year{'s' if years > 1 else ''}"
            if months > 0:
                result += " and "
        if months > 0:
            result += f"{months} month{'s' if months > 1 else ''}"
        result += " to repay this loan!"
        print(result)
        overpayment = int(payment * periods - principal)
        print(f"Overpayment = {overpayment}")