from .financial_calculator import (
    calculate_home_affordability,
    calculate_personal_loan_affordability,
    calculate_sip,
    calculate_fd,
    calculate_rd,
)


# ============================================================
# DECISION ENGINE
# ============================================================

def make_decision(intent, extracted):

    result = {
        "type": "information",
        "calculation": None,
        "recommendation": None,
    }


    # ========================================================
    # HOME LOAN AFFORDABILITY
    # ========================================================

    if intent == "home_loan_affordability":

        income = extracted.get("monthly_income")

        if income is None:
            income = extracted.get("income")

        house_price = extracted.get("house_price")

        if house_price is None:
            house_price = extracted.get("property_price")

        if income is not None and house_price is not None:

            calculation = calculate_home_affordability(
                monthly_income=float(income),
                house_price=float(house_price),
            )

            result["type"] = "home_loan_affordability"

            result["calculation"] = calculation

            if calculation["affordable"]:

                result["recommendation"] = (
                    "Based on the assumed parameters, "
                    "the estimated EMI is within the "
                    "recommended affordability limit."
                )

            else:

                result["recommendation"] = (
                    "Based on the assumed parameters, "
                    "the estimated EMI is above the "
                    "recommended affordability limit."
                )

        else:

            result["recommendation"] = (
                "Please provide your monthly income "
                "and property price for an affordability estimate."
            )


    # ========================================================
    # PERSONAL LOAN
    # ========================================================

    elif intent == "personal_loan":

        income = extracted.get("monthly_income")

        if income is None:
            income = extracted.get("income")

        loan_amount = extracted.get("loan_amount")

        if loan_amount is None:
            loan_amount = extracted.get("amount")

        if loan_amount is None:
            loan_amount = extracted.get("requested_amount")

        # ----------------------------------------------------
        # We can calculate only when BOTH values exist.
        # ----------------------------------------------------

        if income is not None and loan_amount is not None:

            calculation = calculate_personal_loan_affordability(
                monthly_income=float(income),
                loan_amount=float(loan_amount),
                annual_rate=14.0,
                years=5,
            )

            result["type"] = "personal_loan_affordability"

            result["calculation"] = calculation

            if calculation["affordable"]:

                result["recommendation"] = (
                    "Based on the assumed interest rate and "
                    "tenure, the estimated EMI is within "
                    "40% of the monthly income."
                )

            else:

                result["recommendation"] = (
                    "Based on the assumed interest rate and "
                    "tenure, the estimated EMI is above "
                    "40% of the monthly income."
                )

        elif loan_amount is not None:

            # We know the requested loan but not income.
            calculation = calculate_personal_loan_affordability(
                monthly_income=0,
                loan_amount=float(loan_amount),
                annual_rate=14.0,
                years=5,
            )

            # Don't use the zero-income affordability result
            # as a real eligibility decision.

            calculation["affordable"] = None

            result["type"] = "personal_loan_calculation"

            result["calculation"] = calculation

            result["recommendation"] = (
                "Please provide your monthly income to estimate "
                "personal-loan affordability."
            )

        else:

            result["recommendation"] = (
                "Please provide the personal-loan amount "
                "and your monthly income for an estimate."
            )


    # ========================================================
    # SIP
    # ========================================================

    elif intent == "sip":

        amount = extracted.get("monthly_investment")

        if amount is not None:

            result["type"] = "sip_calculation"

            result["calculation"] = calculate_sip(
                monthly_investment=float(amount),
                annual_return=12,
                years=10,
            )

            result["recommendation"] = (
                "This is an illustrative SIP estimate. "
                "Actual returns can vary."
            )

        else:

            result["recommendation"] = (
                "Please provide the monthly SIP amount "
                "for an estimate."
            )


    # ========================================================
    # FD
    # ========================================================

    elif intent == "fd":

        amount = extracted.get("amount")

        if amount is None:
            amount = extracted.get("principal")

        if amount is not None:

            result["type"] = "fd_calculation"

            result["calculation"] = calculate_fd(
                principal=float(amount),
                annual_rate=7,
                years=1,
            )

            result["recommendation"] = (
                "This FD calculation uses an illustrative "
                "interest rate of 7%."
            )

        else:

            result["recommendation"] = (
                "Please provide the FD amount for an estimate."
            )


    # ========================================================
    # RD
    # ========================================================

    elif intent == "rd":

        amount = extracted.get("monthly_deposit")

        if amount is None:
            amount = extracted.get("monthly_investment")

        if amount is not None:

            result["type"] = "rd_calculation"

            result["calculation"] = calculate_rd(
                monthly_deposit=float(amount),
                annual_rate=7,
                years=1,
            )

            result["recommendation"] = (
                "This RD calculation uses an illustrative "
                "interest rate of 7%."
            )

        else:

            result["recommendation"] = (
                "Please provide the monthly RD amount "
                "for an estimate."
            )


    # ========================================================
    # OTHER INTENTS
    # ========================================================

    else:

        result["type"] = "information"

        result["calculation"] = None

        result["recommendation"] = None


    return result