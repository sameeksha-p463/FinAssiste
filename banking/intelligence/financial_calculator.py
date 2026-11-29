import math


# ============================================================
# EMI CALCULATOR
# ============================================================

def calculate_emi(principal, annual_rate, years):
    """
    Calculate monthly EMI.

    principal   = loan amount
    annual_rate = annual interest rate in %
    years       = loan tenure in years
    """

    principal = float(principal)
    annual_rate = float(annual_rate)
    years = float(years)

    months = int(years * 12)

    if principal <= 0:
        return 0

    if months <= 0:
        return 0

    # Zero-interest case
    if annual_rate == 0:
        return round(principal / months, 2)

    monthly_rate = annual_rate / 12 / 100

    emi = (
        principal
        * monthly_rate
        * math.pow(1 + monthly_rate, months)
        / (
            math.pow(1 + monthly_rate, months) - 1
        )
    )

    return round(emi, 2)


# ============================================================
# HOME LOAN AFFORDABILITY
# ============================================================

def calculate_home_affordability(
    monthly_income,
    house_price,
    annual_rate=8.5,
    years=20
):
    """
    Estimate home-loan affordability.

    Assumptions:
    - Maximum EMI = 40% of monthly income
    - Down payment = 20%
    - Loan = 80% of property price
    """

    monthly_income = float(monthly_income)
    house_price = float(house_price)

    max_emi = monthly_income * 0.40

    down_payment = house_price * 0.20

    loan_amount = house_price - down_payment

    emi = calculate_emi(
        principal=loan_amount,
        annual_rate=annual_rate,
        years=years
    )

    affordable = emi <= max_emi

    return {
        "monthly_income": round(monthly_income, 2),
        "house_price": round(house_price, 2),
        "down_payment": round(down_payment, 2),
        "loan_amount": round(loan_amount, 2),
        "annual_interest_rate": annual_rate,
        "tenure_years": years,
        "max_affordable_emi": round(max_emi, 2),
        "estimated_emi": round(emi, 2),
        "affordable": affordable,
    }


# ============================================================
# PERSONAL LOAN AFFORDABILITY
# ============================================================

def calculate_personal_loan_affordability(
    monthly_income,
    loan_amount,
    annual_rate=14.0,
    years=5
):
    """
    Estimate personal-loan affordability.

    IMPORTANT:
    This is NOT a bank eligibility decision.

    Assumptions:
    - Maximum EMI = 40% of monthly income
    - Interest rate = 14% per year
    - Tenure = 5 years
    """

    monthly_income = float(monthly_income)
    loan_amount = float(loan_amount)

    max_emi = monthly_income * 0.40

    emi = calculate_emi(
        principal=loan_amount,
        annual_rate=annual_rate,
        years=years
    )

    total_payment = emi * years * 12

    total_interest = total_payment - loan_amount

    affordable = emi <= max_emi

    return {
        "monthly_income": round(monthly_income, 2),
        "loan_amount": round(loan_amount, 2),
        "annual_interest_rate": annual_rate,
        "tenure_years": years,
        "max_affordable_emi": round(max_emi, 2),
        "estimated_emi": round(emi, 2),
        "total_payment": round(total_payment, 2),
        "total_interest": round(total_interest, 2),
        "affordable": affordable,
    }


# ============================================================
# SIP CALCULATOR
# ============================================================

def calculate_sip(
    monthly_investment,
    annual_return=12,
    years=10
):
    """
    Estimate SIP future value.
    """

    monthly_investment = float(monthly_investment)
    annual_return = float(annual_return)
    years = int(years)

    months = years * 12

    monthly_rate = annual_return / 12 / 100

    if monthly_rate == 0:
        future_value = monthly_investment * months
    else:
        future_value = (
            monthly_investment
            * (
                ((1 + monthly_rate) ** months - 1)
                / monthly_rate
            )
            * (1 + monthly_rate)
        )

    invested_amount = monthly_investment * months

    estimated_return = future_value - invested_amount

    return {
        "monthly_investment": round(monthly_investment, 2),
        "annual_return": annual_return,
        "years": years,
        "invested_amount": round(invested_amount, 2),
        "estimated_return": round(estimated_return, 2),
        "future_value": round(future_value, 2),
    }


# ============================================================
# FIXED DEPOSIT CALCULATOR
# ============================================================

def calculate_fd(
    principal,
    annual_rate=7,
    years=1
):
    """
    Simple FD estimate using annual compounding.
    """

    principal = float(principal)
    annual_rate = float(annual_rate)
    years = float(years)

    maturity_amount = (
        principal
        * ((1 + annual_rate / 100) ** years)
    )

    interest = maturity_amount - principal

    return {
        "principal": round(principal, 2),
        "annual_rate": annual_rate,
        "years": years,
        "interest": round(interest, 2),
        "maturity_amount": round(maturity_amount, 2),
    }


# ============================================================
# RECURRING DEPOSIT CALCULATOR
# ============================================================

def calculate_rd(
    monthly_deposit,
    annual_rate=7,
    years=1
):
    """
    Approximate RD maturity using monthly compounding.
    """

    monthly_deposit = float(monthly_deposit)
    annual_rate = float(annual_rate)
    years = int(years)

    months = years * 12

    monthly_rate = annual_rate / 12 / 100

    if monthly_rate == 0:
        maturity_amount = monthly_deposit * months
    else:
        maturity_amount = (
            monthly_deposit
            * (
                ((1 + monthly_rate) ** months - 1)
                / monthly_rate
            )
        )

    invested_amount = monthly_deposit * months

    interest = maturity_amount - invested_amount

    return {
        "monthly_deposit": round(monthly_deposit, 2),
        "annual_rate": annual_rate,
        "years": years,
        "invested_amount": round(invested_amount, 2),
        "interest": round(interest, 2),
        "maturity_amount": round(maturity_amount, 2),
    }