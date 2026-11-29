import re

from .language_processor import (
    detect_language,
    get_language_name,
)

from .intent import detect_intent

from .decision_engine import make_decision

from .response_translator import (
    personal_loan_response,
    home_affordability_response,
    information_response,
    unknown_response,
)


# ============================================================
# MONEY PARSER
# ============================================================

def parse_single_amount(number, unit=None):
    """
    Convert:

        70,000
        4 lakh
        35 lakhs
        1 crore

    into rupee value.
    """

    try:
        value = float(
            str(number)
            .replace(",", "")
            .strip()
        )
    except (ValueError, TypeError):
        return None

    if unit:
        unit = unit.lower().strip()

        if unit in [
            "lakh",
            "lakhs",
            "lac",
            "lacs",
        ]:
            value *= 100000

        elif unit in [
            "crore",
            "crores",
            "cr",
        ]:
            value *= 10000000

    return value


# ============================================================
# EXTRACT ALL NUMERIC / MONEY AMOUNTS
# ============================================================

def extract_all_amounts(text):
    """
    Extract amounts such as:

        ₹70,000
        Rs 70000
        INR 70000
        5000
        35 lakh
        4 lakhs
        1 crore
    """

    if not text:
        return []

    pattern = r"""
        (?:₹|rs\.?|inr)?
        \s*
        (\d[\d,]*(?:\.\d+)?)
        \s*
        (crore|crores|cr|lakh|lakhs|lac|lacs)?
    """

    matches = re.findall(
        pattern,
        text,
        re.IGNORECASE | re.VERBOSE,
    )

    amounts = []

    for number, unit in matches:

        value = parse_single_amount(
            number,
            unit,
        )

        if value is not None:
            amounts.append(value)

    return amounts


# ============================================================
# PERSONAL LOAN EXTRACTION
# ============================================================

def extract_personal_loan_values(question, extracted):

    amounts = extract_all_amounts(question)

    if not amounts:
        return extracted

    # --------------------------------------------------------
    # FIND MONTHLY INCOME
    # --------------------------------------------------------

    income = None

    income_patterns = [

        # I earn ₹70,000
        # salary is 70000
        # my income is 70000

        r"""
        (?:earn|earning|salary|income|make|making)
        (?:\s+\w+){0,5}
        \s*
        (?:₹|rs\.?|inr)?
        \s*
        (\d[\d,]*(?:\.\d+)?)
        \s*
        (crore|crores|cr|lakh|lakhs|lac|lacs)?
        """,

        # ₹70,000 per month
        # 70000 monthly

        r"""
        (?:₹|rs\.?|inr)?
        \s*
        (\d[\d,]*(?:\.\d+)?)
        \s*
        (crore|crores|cr|lakh|lakhs|lac|lacs)?
        \s*
        (?:per\s+month|monthly|a\s+month)
        """,

        # monthly income is ₹70000
        # salary is 70000

        r"""
        (?:monthly\s+income|monthly\s+salary|income|salary)
        \s*
        (?:is|of|:)?
        \s*
        (?:₹|rs\.?|inr)?
        \s*
        (\d[\d,]*(?:\.\d+)?)
        \s*
        (crore|crores|cr|lakh|lakhs|lac|lacs)?
        """,
    ]

    for pattern in income_patterns:

        match = re.search(
            pattern,
            question,
            re.IGNORECASE | re.VERBOSE,
        )

        if match:

            number = match.group(1)

            unit = None

            if len(match.groups()) >= 2:
                unit = match.group(2)

            income = parse_single_amount(
                number,
                unit,
            )

            if income is not None:
                break

    if income is not None:

        extracted["monthly_income"] = income
        extracted["income"] = income

    # --------------------------------------------------------
    # FIND LOAN AMOUNT
    # --------------------------------------------------------

    loan_amount = None

    loan_patterns = [

        # personal loan of ₹4 lakh
        # loan for 4 lakh

        r"""
        (?:personal\s+loan|loan)
        (?:\s+\w+){0,5}
        \s*
        (?:of|for|worth|amount(?:ing)?\s+to)?
        \s*
        (?:₹|rs\.?|inr)?
        \s*
        (\d[\d,]*(?:\.\d+)?)
        \s*
        (crore|crores|cr|lakh|lakhs|lac|lacs)?
        """,

        # I need ₹4 lakh personal loan

        r"""
        (?:need|want|require|borrow)
        \s*
        (?:a|an)?
        \s*
        (?:₹|rs\.?|inr)?
        \s*
        (\d[\d,]*(?:\.\d+)?)
        \s*
        (crore|crores|cr|lakh|lakhs|lac|lacs)?
        \s*
        (?:personal\s+)?
        loan
        """,

        # loan amount is ₹4 lakh

        r"""
        (?:loan\s+amount|requested\s+loan|requested\s+amount)
        \s*
        (?:is|of|:)?
        \s*
        (?:₹|rs\.?|inr)?
        \s*
        (\d[\d,]*(?:\.\d+)?)
        \s*
        (crore|crores|cr|lakh|lakhs|lac|lacs)?
        """,
    ]

    for pattern in loan_patterns:

        match = re.search(
            pattern,
            question,
            re.IGNORECASE | re.VERBOSE,
        )

        if match:

            number = match.group(1)

            unit = None

            if len(match.groups()) >= 2:
                unit = match.group(2)

            loan_amount = parse_single_amount(
                number,
                unit,
            )

            if loan_amount is not None:
                break

    # --------------------------------------------------------
    # FALLBACK
    # --------------------------------------------------------

    if loan_amount is None and amounts:

        if income is not None:

            remaining = [
                amount
                for amount in amounts
                if amount != income
            ]

            if remaining:
                loan_amount = remaining[-1]

        else:

            loan_amount = amounts[-1]

    # --------------------------------------------------------
    # SAVE LOAN AMOUNT
    # --------------------------------------------------------

    if loan_amount is not None:

        extracted["loan_amount"] = loan_amount
        extracted["requested_amount"] = loan_amount

    return extracted


# ============================================================
# HOME LOAN AFFORDABILITY EXTRACTION
# ============================================================

def extract_home_loan_values(
    question,
    extracted,
    amounts,
):

    income = None

    # --------------------------------------------------------
    # FIND INCOME
    # --------------------------------------------------------

    income_patterns = [

        r"""
        (?:earn|earning|salary|income|make|making)
        (?:\s+\w+){0,5}
        \s*
        (?:₹|rs\.?|inr)?
        \s*
        (\d[\d,]*(?:\.\d+)?)
        \s*
        (crore|crores|cr|lakh|lakhs|lac|lacs)?
        """,

        r"""
        (?:₹|rs\.?|inr)?
        \s*
        (\d[\d,]*(?:\.\d+)?)
        \s*
        (crore|crores|cr|lakh|lakhs|lac|lacs)?
        \s*
        (?:per\s+month|monthly|a\s+month)
        """,

        r"""
        (?:monthly\s+income|monthly\s+salary|income|salary)
        \s*
        (?:is|of|:)?
        \s*
        (?:₹|rs\.?|inr)?
        \s*
        (\d[\d,]*(?:\.\d+)?)
        \s*
        (crore|crores|cr|lakh|lakhs|lac|lacs)?
        """,
    ]

    for pattern in income_patterns:

        match = re.search(
            pattern,
            question,
            re.IGNORECASE | re.VERBOSE,
        )

        if match:

            number = match.group(1)

            unit = None

            if len(match.groups()) >= 2:
                unit = match.group(2)

            income = parse_single_amount(
                number,
                unit,
            )

            if income is not None:
                break

    if income is not None:

        extracted["monthly_income"] = income
        extracted["income"] = income

    # --------------------------------------------------------
    # FIND HOUSE PRICE
    # --------------------------------------------------------

    house_price = None

    if amounts:

        if income is not None:

            remaining = [
                amount
                for amount in amounts
                if amount != income
            ]

            if remaining:
                house_price = remaining[-1]

        else:

            house_price = amounts[-1]

    if house_price is not None:

        extracted["house_price"] = house_price
        extracted["property_price"] = house_price

    return extracted


# ============================================================
# CAR LOAN EXTRACTION
# ============================================================

def extract_car_loan_values(
    question,
    extracted,
):

    amounts = extract_all_amounts(question)

    if not amounts:
        return extracted

    # --------------------------------------------------------
    # FIND MONTHLY INCOME
    # --------------------------------------------------------

    income = None

    income_patterns = [

        # I earn ₹70,000
        # I make 70000

        r"""
        (?:earn|earning|salary|income|make|making)
        (?:\s+\w+){0,5}
        \s*
        (?:₹|rs\.?|inr)?
        \s*
        (\d[\d,]*(?:\.\d+)?)
        \s*
        (crore|crores|cr|lakh|lakhs|lac|lacs)?
        """,

        # ₹70,000 per month
        # 70000 monthly

        r"""
        (?:₹|rs\.?|inr)?
        \s*
        (\d[\d,]*(?:\.\d+)?)
        \s*
        (crore|crores|cr|lakh|lakhs|lac|lacs)?
        \s*
        (?:per\s+month|monthly|a\s+month)
        """,

        # monthly income is 70000

        r"""
        (?:monthly\s+income|monthly\s+salary)
        \s*
        (?:is|of|:)?
        \s*
        (?:₹|rs\.?|inr)?
        \s*
        (\d[\d,]*(?:\.\d+)?)
        \s*
        (crore|crores|cr|lakh|lakhs|lac|lacs)?
        """,
    ]

    for pattern in income_patterns:

        match = re.search(
            pattern,
            question,
            re.IGNORECASE | re.VERBOSE,
        )

        if match:

            number = match.group(1)

            unit = None

            if len(match.groups()) >= 2:
                unit = match.group(2)

            income = parse_single_amount(
                number,
                unit,
            )

            if income is not None:
                break

    if income is not None:

        extracted["monthly_income"] = income
        extracted["income"] = income

    # --------------------------------------------------------
    # FIND CAR PRICE
    # --------------------------------------------------------

    car_price = None

    car_price_patterns = [

        # car costs ₹8 lakh
        # car price is ₹8 lakh

        r"""
        (?:car|vehicle)
        \s*
        (?:costs?|price|worth|value)
        \s*
        (?:is|of)?
        \s*
        (?:₹|rs\.?|inr)?
        \s*
        (\d[\d,]*(?:\.\d+)?)
        \s*
        (crore|crores|cr|lakh|lakhs|lac|lacs)?
        """,

        # ₹8 lakh car
        # 8 lakh car

        r"""
        (?:₹|rs\.?|inr)?
        \s*
        (\d[\d,]*(?:\.\d+)?)
        \s*
        (crore|crores|cr|lakh|lakhs|lac|lacs)?
        \s+
        (?:car|vehicle)
        """,

        # buy a ₹8 lakh car

        r"""
        (?:buy|purchase|get)
        (?:\s+\w+){0,4}
        \s*
        (?:₹|rs\.?|inr)?
        \s*
        (\d[\d,]*(?:\.\d+)?)
        \s*
        (crore|crores|cr|lakh|lakhs|lac|lacs)?
        \s*
        (?:car|vehicle)
        """,
    ]

    for pattern in car_price_patterns:

        match = re.search(
            pattern,
            question,
            re.IGNORECASE | re.VERBOSE,
        )

        if match:

            number = match.group(1)

            unit = None

            if len(match.groups()) >= 2:
                unit = match.group(2)

            car_price = parse_single_amount(
                number,
                unit,
            )

            if car_price is not None:
                break

    # --------------------------------------------------------
    # FALLBACK
    # --------------------------------------------------------

    if car_price is None:

        if income is not None:

            remaining = [
                amount
                for amount in amounts
                if amount != income
            ]

            if remaining:
                car_price = remaining[-1]

        else:

            car_price = amounts[-1]

    # --------------------------------------------------------
    # SAVE CAR PRICE
    # --------------------------------------------------------

    if car_price is not None:

        extracted["car_price"] = car_price
        extracted["vehicle_price"] = car_price
        extracted["amount"] = car_price

    return extracted


# ============================================================
# SIP EXTRACTION
# ============================================================

def extract_sip_value(
    question,
    amounts,
):

    """
    Extract SIP monthly investment amount.

    Examples:

        I want to invest 5000 per month in SIP
        I want to invest ₹5000 per month in SIP
        I want to invest Rs 5,000 per month in SIP
        SIP 5000
        SIP of 5000
        monthly SIP 5000
        5000 SIP
        I invest 5000 monthly
    """

    if not question:
        return None

    amount = None

    # --------------------------------------------------------
    # PATTERN 1
    # --------------------------------------------------------

    pattern_1 = r"""
        (?:invest|investment|investing)
        .*?
        (?:₹|rs\.?|inr)?
        \s*
        (\d[\d,]*(?:\.\d+)?)
        \s*
        (lakh|lakhs|crore|crores|cr|lac|lacs)?
    """

    match = re.search(
        pattern_1,
        question,
        re.IGNORECASE | re.VERBOSE,
    )

    if match:

        amount = parse_single_amount(
            match.group(1),
            match.group(2),
        )

    # --------------------------------------------------------
    # PATTERN 2
    # --------------------------------------------------------

    if amount is None:

        pattern_2 = r"""
            (?:₹|rs\.?|inr)?
            \s*
            (\d[\d,]*(?:\.\d+)?)
            \s*
            (lakh|lakhs|crore|crores|cr|lac|lacs)?
            \s*
            (?:per\s+month|monthly|a\s+month)
        """

        match = re.search(
            pattern_2,
            question,
            re.IGNORECASE | re.VERBOSE,
        )

        if match:

            amount = parse_single_amount(
                match.group(1),
                match.group(2),
            )

    # --------------------------------------------------------
    # PATTERN 3
    # --------------------------------------------------------

    if amount is None:

        pattern_3 = r"""
            (?:monthly\s+)?
            sip
            \s*
            (?:of|is|:)?
            \s*
            (?:₹|rs\.?|inr)?
            \s*
            (\d[\d,]*(?:\.\d+)?)
            \s*
            (lakh|lakhs|crore|crores|cr|lac|lacs)?
        """

        match = re.search(
            pattern_3,
            question,
            re.IGNORECASE | re.VERBOSE,
        )

        if match:

            amount = parse_single_amount(
                match.group(1),
                match.group(2),
            )

    # --------------------------------------------------------
    # PATTERN 4
    # --------------------------------------------------------

    if amount is None:

        pattern_4 = r"""
            (?:₹|rs\.?|inr)?
            \s*
            (\d[\d,]*(?:\.\d+)?)
            \s*
            sip
        """

        match = re.search(
            pattern_4,
            question,
            re.IGNORECASE | re.VERBOSE,
        )

        if match:

            amount = parse_single_amount(
                match.group(1),
            )

    # --------------------------------------------------------
    # PATTERN 5
    # --------------------------------------------------------

    if amount is None:

        numbers = re.findall(
            r"(?<!\w)\d[\d,]*(?:\.\d+)?(?!\w)",
            question,
        )

        if numbers:

            amount = parse_single_amount(
                numbers[0],
            )

    # --------------------------------------------------------
    # FINAL FALLBACK
    # --------------------------------------------------------

    if amount is None and amounts:

        amount = amounts[0]

    return amount


# ============================================================
# FINANCIAL VALUE EXTRACTION
# ============================================================

def extract_financial_values(
    question,
    intent,
):

    extracted = {}

    amounts = extract_all_amounts(question)

    # ========================================================
    # PERSONAL LOAN
    # ========================================================

    if intent == "personal_loan":

        extracted = extract_personal_loan_values(
            question,
            extracted,
        )

    # ========================================================
    # HOME LOAN AFFORDABILITY
    # ========================================================

    elif intent == "home_loan_affordability":

        extracted = extract_home_loan_values(
            question,
            extracted,
            amounts,
        )

    # ========================================================
    # SIP
    # ========================================================

    elif intent == "sip":

        amount = extract_sip_value(
            question,
            amounts,
        )

        if amount is not None:

            extracted["monthly_investment"] = amount
            extracted["amount"] = amount

    # ========================================================
    # FIXED DEPOSIT
    # ========================================================

    elif intent == "fd":

        if amounts:

            extracted["amount"] = amounts[0]
            extracted["principal"] = amounts[0]

    # ========================================================
    # RECURRING DEPOSIT
    # ========================================================

    elif intent == "rd":

        if amounts:

            extracted["monthly_deposit"] = amounts[0]
            extracted["amount"] = amounts[0]

    # ========================================================
    # CAR LOAN
    # ========================================================

    elif intent == "car_loan":

        extracted = extract_car_loan_values(
            question,
            extracted,
        )

    # ========================================================
    # GENERAL
    # ========================================================

    else:

        if amounts:
            extracted["amount"] = amounts[0]

    # ========================================================
    # ORIGINAL QUESTION
    # ========================================================

    extracted["original_question"] = question

    return extracted


# ============================================================
# CAR LOAN CALCULATOR
# ============================================================

def calculate_car_loan(
    monthly_income,
    car_price,
    annual_rate=9.0,
    years=7,
):

    """
    Illustrative car-loan affordability calculation.

    Assumptions:

        Down payment = 20%
        Loan = 80% of car price
        Interest rate = 9%
        Tenure = 7 years
        Maximum EMI = 40% of monthly income
    """

    monthly_income = float(monthly_income)
    car_price = float(car_price)

    down_payment = car_price * 0.20

    loan_amount = car_price - down_payment

    months = years * 12

    monthly_rate = annual_rate / 12 / 100

    if monthly_rate == 0:

        emi = loan_amount / months

    else:

        emi = (
            loan_amount
            * monthly_rate
            * (1 + monthly_rate) ** months
            / (
                (1 + monthly_rate) ** months
                - 1
            )
        )

    max_emi = monthly_income * 0.40

    total_payment = emi * months

    total_interest = (
        total_payment - loan_amount
    )

    affordable = emi <= max_emi

    return {

        "monthly_income": round(
            monthly_income,
            2,
        ),

        "car_price": round(
            car_price,
            2,
        ),

        "vehicle_price": round(
            car_price,
            2,
        ),

        "down_payment": round(
            down_payment,
            2,
        ),

        "loan_amount": round(
            loan_amount,
            2,
        ),

        "annual_rate": annual_rate,

        "years": years,

        "months": months,

        "estimated_emi": round(
            emi,
            2,
        ),

        "max_emi": round(
            max_emi,
            2,
        ),

        "total_interest": round(
            total_interest,
            2,
        ),

        "total_payment": round(
            total_payment,
            2,
        ),

        "affordable": affordable,
    }


# ============================================================
# CAR LOAN RESPONSE
# ============================================================

def car_loan_calculation_response(
    calculation,
    language="english",
):

    monthly_income = calculation.get(
        "monthly_income",
        0,
    )

    car_price = calculation.get(
        "car_price",
        0,
    )

    down_payment = calculation.get(
        "down_payment",
        0,
    )

    loan_amount = calculation.get(
        "loan_amount",
        0,
    )

    emi = calculation.get(
        "estimated_emi",
        0,
    )

    max_emi = calculation.get(
        "max_emi",
        0,
    )

    interest = calculation.get(
        "total_interest",
        0,
    )

    years = calculation.get(
        "years",
        7,
    )

    rate = calculation.get(
        "annual_rate",
        9,
    )

    affordable = calculation.get(
        "affordable",
    )

    if language == "hindi":

        status = (
            "✅ यह कार लोन अनुमान के अनुसार आपकी आय के हिसाब से वहनीय है।"
            if affordable
            else
            "❌ यह कार लोन अनुमान के अनुसार आपकी आय के हिसाब से वहनीय नहीं है।"
        )

        return f"""
🚗 कार लोन वहनीयता अनुमान

मासिक आय: ₹{monthly_income:,.0f}

कार की कीमत: ₹{car_price:,.0f}

डाउन पेमेंट (20%): ₹{down_payment:,.0f}

अनुमानित लोन राशि: ₹{loan_amount:,.0f}

ब्याज दर: {rate}% प्रति वर्ष

अवधि: {years} वर्ष

अनुमानित EMI: ₹{emi:,.0f}

आय के 40% के आधार पर अधिकतम EMI: ₹{max_emi:,.0f}

अनुमानित कुल ब्याज: ₹{interest:,.0f}

{status}

⚠️ यह केवल एक अनुमान है। वास्तविक EMI, ब्याज दर और लोन स्वीकृति बैंक की शर्तों, क्रेडिट प्रोफाइल और मौजूदा EMI पर निर्भर करेगी।
""".strip()

    if language == "kannada":

        status = (
            "✅ ಈ ಅಂದಾಜಿನ ಪ್ರಕಾರ ಕಾರ್ ಸಾಲವು ನಿಮ್ಮ ಆದಾಯಕ್ಕೆ ಕೈಗೆಟುಕುವಂತಿದೆ."
            if affordable
            else
            "❌ ಈ ಅಂದಾಜಿನ ಪ್ರಕಾರ ಕಾರ್ ಸಾಲವು ನಿಮ್ಮ ಆದಾಯಕ್ಕೆ ಕೈಗೆಟುಕುವಂತಿಲ್ಲ."
        )

        return f"""
🚗 ಕಾರ್ ಸಾಲದ ಕೈಗೆಟುಕುವಿಕೆ ಅಂದಾಜು

ತಿಂಗಳ ಆದಾಯ: ₹{monthly_income:,.0f}

ಕಾರಿನ ಬೆಲೆ: ₹{car_price:,.0f}

ಡೌನ್ ಪೇಮೆಂಟ್ (20%): ₹{down_payment:,.0f}

ಅಂದಾಜು ಸಾಲದ ಮೊತ್ತ: ₹{loan_amount:,.0f}

ಬಡ್ಡಿದರ: ವರ್ಷಕ್ಕೆ {rate}%

ಅವಧಿ: {years} ವರ್ಷಗಳು

ಅಂದಾಜು EMI: ₹{emi:,.0f}

ಆದಾಯದ 40% ಆಧಾರದ ಗರಿಷ್ಠ EMI: ₹{max_emi:,.0f}

ಅಂದಾಜು ಒಟ್ಟು ಬಡ್ಡಿ: ₹{interest:,.0f}

{status}

⚠️ ಇದು ಕೇವಲ ಅಂದಾಜು. ನಿಜವಾದ EMI, ಬಡ್ಡಿದರ ಮತ್ತು ಸಾಲದ ಅನುಮೋದನೆಯು ಬ್ಯಾಂಕಿನ ನಿಯಮಗಳು, ಕ್ರೆಡಿಟ್ ಪ್ರೊಫೈಲ್ ಮತ್ತು ಈಗಿರುವ EMIಗಳನ್ನು ಅವಲಂಬಿಸಿರುತ್ತದೆ.
""".strip()

    if language == "tamil":

        status = (
            "✅ இந்த மதிப்பீட்டின்படி கார் கடன் உங்கள் வருமானத்திற்கு ஏற்றதாக உள்ளது."
            if affordable
            else
            "❌ இந்த மதிப்பீட்டின்படி கார் கடன் உங்கள் வருமானத்திற்கு ஏற்றதாக இல்லை."
        )

        return f"""
🚗 கார் கடன் செலுத்தும் திறன் மதிப்பீடு

மாத வருமானம்: ₹{monthly_income:,.0f}

காரின் விலை: ₹{car_price:,.0f}

முன்பணம் (20%): ₹{down_payment:,.0f}

மதிப்பிடப்பட்ட கடன் தொகை: ₹{loan_amount:,.0f}

வட்டி விகிதம்: ஆண்டுக்கு {rate}%

காலம்: {years} ஆண்டுகள்

மதிப்பிடப்பட்ட EMI: ₹{emi:,.0f}

வருமானத்தின் 40% அடிப்படையிலான அதிகபட்ச EMI: ₹{max_emi:,.0f}

மதிப்பிடப்பட்ட மொத்த வட்டி: ₹{interest:,.0f}

{status}

⚠️ இது ஒரு மதிப்பீடு மட்டுமே. உண்மையான EMI, வட்டி விகிதம் மற்றும் கடன் ஒப்புதல் ஆகியவை வங்கியின் விதிமுறைகள், கிரெடிட் சுயவிவரம் மற்றும் ஏற்கனவே உள்ள EMI-களைப் பொறுத்தது.
""".strip()

    # ========================================================
    # ENGLISH
    # ========================================================

    status = (
        "✅ Based on this estimate, the car loan appears affordable for your income."
        if affordable
        else
        "❌ Based on this estimate, the car loan may not be affordable for your income."
    )

    return f"""
🚗 Car Loan Affordability Estimate

Monthly income: ₹{monthly_income:,.0f}

Car price: ₹{car_price:,.0f}

Down payment (20%): ₹{down_payment:,.0f}

Estimated loan amount: ₹{loan_amount:,.0f}

Interest rate: {rate}% per year

Tenure: {years} years

Estimated EMI: ₹{emi:,.0f}

Maximum EMI based on 40% of income: ₹{max_emi:,.0f}

Estimated total interest: ₹{interest:,.0f}

{status}

⚠️ This is only an illustrative estimate. Actual EMI, interest rate and loan approval depend on the lender, your credit profile and existing EMIs.
""".strip()


# ============================================================
# GENERAL INFORMATION
# ============================================================

def general_information_response(
    intent,
    language="english",
):

    if intent == "home_loan":

        return """
🏠 Home Loan

A home loan can be used to purchase or construct a house.

Eligibility generally depends on your income, credit profile,
existing EMIs, property price, down payment and the lender's criteria.

If you provide your monthly income and house price,
I can calculate an estimated EMI and affordability.
""".strip()

    if intent == "car_loan":

        if language == "hindi":

            return """
🚗 कार लोन

कार खरीदने के लिए कार लोन का उपयोग किया जा सकता है।

पात्रता आपकी आय, क्रेडिट प्रोफाइल, मौजूदा EMI,
कार की कीमत और बैंक के नियमों पर निर्भर करती है।

यदि आप अपनी मासिक आय और कार की कीमत बताएं,
तो मैं अनुमानित EMI और वहनीयता की गणना कर सकता हूँ।
""".strip()

        if language == "kannada":

            return """
🚗 ಕಾರ್ ಸಾಲ

ಕಾರನ್ನು ಖರೀದಿಸಲು ಕಾರ್ ಸಾಲವನ್ನು ಬಳಸಬಹುದು.

ಅರ್ಹತೆಯು ನಿಮ್ಮ ಆದಾಯ, ಕ್ರೆಡಿಟ್ ಪ್ರೊಫೈಲ್,
ಈಗಿರುವ EMI, ಕಾರಿನ ಬೆಲೆ ಮತ್ತು ಬ್ಯಾಂಕಿನ ನಿಯಮಗಳನ್ನು ಅವಲಂಬಿಸಿರುತ್ತದೆ.

ನಿಮ್ಮ ತಿಂಗಳ ಆದಾಯ ಮತ್ತು ಕಾರಿನ ಬೆಲೆಯನ್ನು ತಿಳಿಸಿದರೆ,
ನಾನು ಅಂದಾಜು EMI ಮತ್ತು ಕೈಗೆಟುಕುವಿಕೆಯನ್ನು ಲೆಕ್ಕ ಹಾಕಬಹುದು.
""".strip()

        if language == "tamil":

            return """
🚗 கார் கடன்

கார் வாங்குவதற்கு கார் கடனைப் பயன்படுத்தலாம்.

தகுதி உங்கள் வருமானம், கிரெடிட் சுயவிவரம்,
ஏற்கனவே உள்ள EMI, காரின் விலை மற்றும் வங்கியின் விதிமுறைகளைப் பொறுத்தது.

உங்கள் மாத வருமானம் மற்றும் காரின் விலையை தெரிவித்தால்,
மதிப்பிடப்பட்ட EMI மற்றும் செலுத்தும் திறனை கணக்கிட முடியும்.
""".strip()

        return """
🚗 Car Loan

A car loan can be used to finance the purchase of a vehicle.

Eligibility generally depends on your income, credit profile,
existing EMIs, vehicle price and the lender's criteria.

If you provide your monthly income and car price,
I can calculate an estimated EMI and affordability.
""".strip()

    if intent == "fd":

        return """
🏦 Fixed Deposit (FD)

A Fixed Deposit allows you to deposit a lump sum
with a bank for a fixed period.

The bank pays interest on the deposit,
and you receive the maturity amount at the end of the tenure.

If you provide the deposit amount and tenure,
I can calculate the estimated interest and maturity amount.
""".strip()

    if intent == "sip":

        return """
📈 SIP

A Systematic Investment Plan (SIP) allows you to invest
a fixed amount regularly, usually every month, in a mutual fund.

If you provide your monthly investment and investment period,
I can calculate an illustrative future value and estimated return.
""".strip()

    if intent == "rd":

        return """
🏦 Recurring Deposit (RD)

A Recurring Deposit allows you to deposit a fixed amount
regularly, usually every month, for a selected tenure.

If you provide your monthly deposit and tenure,
I can calculate an estimated maturity amount.
""".strip()

    if intent == "personal_loan":

        return """
💰 Personal Loan

A personal loan can be used for personal financial needs.

Eligibility generally depends on your income,
credit profile, existing EMIs and the lender's criteria.

If you provide your monthly income and required loan amount,
I can calculate an estimated EMI and affordability.
""".strip()

    return None


# ============================================================
# CALCULATION RESPONSE
# ============================================================

def calculation_response(
    intent,
    calculation,
    language,
):

    if not calculation:
        return None

    # ========================================================
    # SIP
    # ========================================================

    if intent == "sip":

        invested = calculation.get(
            "invested_amount",
            0,
        )

        future_value = calculation.get(
            "future_value",
            0,
        )

        estimated_return = calculation.get(
            "estimated_return",
            0,
        )

        monthly = calculation.get(
            "monthly_investment",
            0,
        )

        if language == "hindi":

            return f"""
📊 SIP अनुमान

मासिक निवेश: ₹{monthly:,.0f}

कुल निवेश: ₹{invested:,.0f}

अनुमानित रिटर्न: ₹{estimated_return:,.0f}

अनुमानित भविष्य मूल्य: ₹{future_value:,.0f}

⚠️ यह एक अनुमान है। वास्तविक म्यूचुअल फंड रिटर्न बाजार के प्रदर्शन पर निर्भर करता है।
""".strip()

        if language == "kannada":

            return f"""
📊 SIP ಅಂದಾಜು

ತಿಂಗಳ ಹೂಡಿಕೆ: ₹{monthly:,.0f}

ಒಟ್ಟು ಹೂಡಿಕೆ: ₹{invested:,.0f}

ಅಂದಾಜು ಲಾಭ: ₹{estimated_return:,.0f}

ಅಂದಾಜು ಭವಿಷ್ಯದ ಮೌಲ್ಯ: ₹{future_value:,.0f}

⚠️ ಇದು ಕೇವಲ ಅಂದಾಜು. ನಿಜವಾದ ಮ್ಯೂಚುವಲ್ ಫಂಡ್ ರಿಟರ್ನ್ ಮಾರುಕಟ್ಟೆಯ ಕಾರ್ಯಕ್ಷಮತೆಯನ್ನು ಅವಲಂಬಿಸಿರುತ್ತದೆ.
""".strip()

        if language == "tamil":

            return f"""
📊 SIP மதிப்பீடு

மாத முதலீடு: ₹{monthly:,.0f}

மொத்த முதலீடு: ₹{invested:,.0f}

மதிப்பிடப்பட்ட வருமானம்: ₹{estimated_return:,.0f}

மதிப்பிடப்பட்ட எதிர்கால மதிப்பு: ₹{future_value:,.0f}

⚠️ இது ஒரு மதிப்பீடு மட்டுமே. உண்மையான மியூச்சுவல் ஃபண்ட் வருமானம் சந்தை செயல்திறனைப் பொறுத்தது.
""".strip()

        return f"""
📊 SIP Estimate

Monthly investment: ₹{monthly:,.0f}

Total invested: ₹{invested:,.0f}

Estimated return: ₹{estimated_return:,.0f}

Estimated future value: ₹{future_value:,.0f}

⚠️ This is an illustrative estimate. Actual mutual-fund returns depend on market performance.
""".strip()

    # ========================================================
    # FD
    # ========================================================

    if intent == "fd":

        principal = calculation.get(
            "principal",
            0,
        )

        interest = calculation.get(
            "interest",
            0,
        )

        maturity = calculation.get(
            "maturity_amount",
            0,
        )

        rate = calculation.get(
            "annual_rate",
            7,
        )

        if language == "hindi":

            return f"""
🏦 फिक्स्ड डिपॉजिट

जमा राशि: ₹{principal:,.0f}

ब्याज दर: {rate}% प्रति वर्ष

अनुमानित ब्याज: ₹{interest:,.0f}

अनुमानित मैच्योरिटी राशि: ₹{maturity:,.0f}

⚠️ यह एक अनुमान है। वास्तविक FD दर बैंक और अवधि के अनुसार अलग हो सकती है।
""".strip()

        if language == "kannada":

            return f"""
🏦 ಫಿಕ್ಸ್ಡ್ ಡೆಪಾಸಿಟ್

ಠೇವಣಿ ಮೊತ್ತ: ₹{principal:,.0f}

ಬಡ್ಡಿದರ: ವರ್ಷಕ್ಕೆ {rate}%

ಅಂದಾಜು ಬಡ್ಡಿ: ₹{interest:,.0f}

ಅಂದಾಜು ಮೆಚ್ಯೂರಿಟಿ ಮೊತ್ತ: ₹{maturity:,.0f}

⚠️ ಇದು ಕೇವಲ ಅಂದಾಜು. ನಿಜವಾದ FD ಬಡ್ಡಿದರ ಬ್ಯಾಂಕ್ ಮತ್ತು ಅವಧಿಯನ್ನು ಅವಲಂಬಿಸಿರುತ್ತದೆ.
""".strip()

        if language == "tamil":

            return f"""
🏦 நிலையான வைப்பு

வைப்பு தொகை: ₹{principal:,.0f}

வட்டி விகிதம்: ஆண்டுக்கு {rate}%

மதிப்பிடப்பட்ட வட்டி: ₹{interest:,.0f}

மதிப்பிடப்பட்ட முதிர்வு தொகை: ₹{maturity:,.0f}

⚠️ இது ஒரு மதிப்பீடு மட்டுமே. உண்மையான FD வட்டி விகிதம் வங்கி மற்றும் காலத்தைப் பொறுத்து மாறலாம்.
""".strip()

        return f"""
🏦 Fixed Deposit Estimate

Deposit amount: ₹{principal:,.0f}

Interest rate: {rate}% per year

Estimated interest: ₹{interest:,.0f}

Estimated maturity amount: ₹{maturity:,.0f}

⚠️ This is an illustrative estimate. Actual FD rates may vary by bank and tenure.
""".strip()

    # ========================================================
    # RD
    # ========================================================

    if intent == "rd":

        monthly = calculation.get(
            "monthly_deposit",
            0,
        )

        invested = calculation.get(
            "invested_amount",
            0,
        )

        interest = calculation.get(
            "interest",
            0,
        )

        maturity = calculation.get(
            "maturity_amount",
            0,
        )

        return f"""
🏦 Recurring Deposit Estimate

Monthly deposit: ₹{monthly:,.0f}

Total invested: ₹{invested:,.0f}

Estimated interest: ₹{interest:,.0f}

Estimated maturity amount: ₹{maturity:,.0f}

⚠️ This is an illustrative estimate. Actual RD rates may vary by bank and tenure.
""".strip()

    return None


# ============================================================
# MAIN QUESTION PROCESSOR
# ============================================================

def process_question(question):

    # ========================================================
    # EMPTY QUESTION
    # ========================================================

    if not question:

        return {
            "question": "",
            "original_question": "",
            "language": "English",
            "language_code": "english",
            "intent": "unknown",
            "extracted": {},
            "decision": {
                "type": "information",
                "calculation": None,
                "recommendation": None,
            },
            "calculation": None,
            "answer": unknown_response("english"),
        }

    question = str(question).strip()

    # ========================================================
    # LANGUAGE
    # ========================================================

    language_code = detect_language(
        question
    )

    language_name = get_language_name(
        language_code
    )

    # ========================================================
    # INTENT
    # ========================================================

    intent = detect_intent(
        question
    )

    # ========================================================
    # EXTRACT VALUES
    # ========================================================

    extracted = extract_financial_values(
        question,
        intent,
    )

    extracted["language"] = language_name
    extracted["language_code"] = language_code

    # ========================================================
    # CAR LOAN
    # ========================================================
    # IMPORTANT:
    # Car affordability is calculated here instead of sending
    # the values to the generic decision engine.
    # This prevents the car price from being confused with the
    # loan amount.
    # ========================================================

    if intent == "car_loan":

        monthly_income = extracted.get(
            "monthly_income"
        )

        car_price = extracted.get(
            "car_price"
        )

        # ----------------------------------------------------
        # BOTH VALUES AVAILABLE
        # ----------------------------------------------------

        if (
            monthly_income is not None
            and car_price is not None
        ):

            car_calculation = calculate_car_loan(
                monthly_income=monthly_income,
                car_price=car_price,
            )

            decision = {
                "type": "car_loan_affordability",
                "calculation": car_calculation,
                "recommendation": (
                    "This is an illustrative car-loan affordability estimate. "
                    "Actual approval depends on the lender, credit profile "
                    "and existing obligations."
                ),
            }

            answer = car_loan_calculation_response(
                car_calculation,
                language_code,
            )

            return {
                "question": question,
                "original_question": question,
                "language": language_name,
                "language_code": language_code,
                "intent": intent,
                "extracted": extracted,
                "decision": decision,
                "calculation": car_calculation,
                "answer": answer,
            }

        # ----------------------------------------------------
        # MISSING VALUES
        # ----------------------------------------------------

        missing = []

        if monthly_income is None:
            missing.append("monthly income")

        if car_price is None:
            missing.append("car price")

        if language_code == "hindi":

            answer = (
                "🚗 कार लोन की वहनीयता की गणना करने के लिए "
                + " और ".join(missing)
                + " बताएं।"
            )

        elif language_code == "kannada":

            answer = (
                "🚗 ಕಾರ್ ಸಾಲದ ಕೈಗೆಟುಕುವಿಕೆಯನ್ನು ಲೆಕ್ಕ ಹಾಕಲು "
                + " ಮತ್ತು ".join(missing)
                + " ತಿಳಿಸಿ."
            )

        elif language_code == "tamil":

            answer = (
                "🚗 கார் கடன் செலுத்தும் திறனை கணக்கிட "
                + " மற்றும் ".join(missing)
                + " தெரிவிக்கவும்."
            )

        else:

            answer = (
                "🚗 To calculate car-loan affordability, "
                "please provide your "
                + " and ".join(missing)
                + "."
            )

        decision = {
            "type": "car_loan_affordability",
            "calculation": None,
            "recommendation": None,
        }

        return {
            "question": question,
            "original_question": question,
            "language": language_name,
            "language_code": language_code,
            "intent": intent,
            "extracted": extracted,
            "decision": decision,
            "calculation": None,
            "answer": answer,
        }

    # ========================================================
    # DECISION ENGINE
    # ========================================================

    decision = make_decision(
        intent,
        extracted,
    )

    if not isinstance(decision, dict):

        decision = {
            "type": "information",
            "calculation": None,
            "recommendation": None,
        }

    calculation = decision.get(
        "calculation"
    )

    # ========================================================
    # RESPONSE
    # ========================================================

    answer = None

    # ========================================================
    # PERSONAL LOAN
    # ========================================================

    if intent == "personal_loan":

        if calculation is not None:

            answer = personal_loan_response(
                calculation,
                language_code,
            )

        else:

            answer = general_information_response(
                "personal_loan",
                language_code,
            )

    # ========================================================
    # HOME LOAN AFFORDABILITY
    # ========================================================

    elif (
        intent == "home_loan_affordability"
        and calculation is not None
    ):

        answer = home_affordability_response(
            calculation,
            language_code,
        )

    # ========================================================
    # HOME LOAN
    # ========================================================

    elif intent == "home_loan":

        answer = general_information_response(
            "home_loan",
            language_code,
        )

    # ========================================================
    # CALCULATIONS
    # ========================================================

    elif calculation is not None:

        answer = calculation_response(
            intent,
            calculation,
            language_code,
        )

        if not answer:

            answer = information_response(
                intent,
                language_code,
            )

        if not answer:

            answer = general_information_response(
                intent,
                language_code,
            )

    # ========================================================
    # FD / SIP / RD INFORMATION
    # ========================================================

    elif intent in [
        "fd",
        "sip",
        "rd",
    ]:

        answer = general_information_response(
            intent,
            language_code,
        )

    # ========================================================
    # UNKNOWN
    # ========================================================

    elif intent == "unknown":

        answer = unknown_response(
            language_code,
        )

    # ========================================================
    # OTHER INFORMATION
    # ========================================================

    else:

        answer = information_response(
            intent,
            language_code,
        )

        if not answer:

            answer = general_information_response(
                intent,
                language_code,
            )

        if not answer:

            answer = unknown_response(
                language_code,
            )

    # ========================================================
    # SAFETY FALLBACK
    # ========================================================

    if not answer:

        answer = unknown_response(
            language_code,
        )

    # ========================================================
    # FINAL RESULT
    # ========================================================

    return {
        "question": question,
        "original_question": question,
        "language": language_name,
        "language_code": language_code,
        "intent": intent,
        "extracted": extracted,
        "decision": decision,
        "calculation": calculation,
        "answer": answer,
    }