# ============================================================
# RESPONSE TRANSLATOR
# ============================================================


def money(value):
    """
    Format Indian currency.
    """

    if value is None:
        return "₹0"

    try:
        value = float(value)
    except (ValueError, TypeError):
        return str(value)

    if value.is_integer():
        return f"₹{int(value):,}"

    return f"₹{value:,.2f}"


# ============================================================
# HOME LOAN AFFORDABILITY RESPONSE
# ============================================================

def home_affordability_response(
    calculation,
    language="english"
):

    if not calculation:
        return (
            "I need your monthly income and house price "
            "to calculate affordability."
        )

    income = money(
        calculation.get("monthly_income", 0)
    )

    house_price = money(
        calculation.get("house_price", 0)
    )

    down_payment = money(
        calculation.get("down_payment", 0)
    )

    loan_amount = money(
        calculation.get("loan_amount", 0)
    )

    emi = money(
        calculation.get("estimated_emi", 0)
    )

    max_emi = money(
        calculation.get("max_affordable_emi", 0)
    )

    affordable = calculation.get("affordable")


    # ========================================================
    # ENGLISH
    # ========================================================

    if language == "english":

        if affordable:

            status = (
                "Based on these assumptions, "
                "the estimated EMI is within "
                "the affordability limit."
            )

        else:

            status = (
                "Based on these assumptions, "
                "the estimated EMI is above "
                "the affordability limit."
            )

        return f"""
🏠 Home Loan Affordability

Monthly income: {income}
House price: {house_price}

Estimated down payment: {down_payment}
Estimated loan amount: {loan_amount}

Estimated EMI: {emi}/month
Recommended maximum EMI: {max_emi}/month

{status}

⚠️ This is only an affordability estimate.
Actual loan approval depends on the lender's
interest rate, tenure, credit profile, existing
EMIs, income verification and other eligibility criteria.
""".strip()


    # ========================================================
    # HINDI
    # ========================================================

    if language == "hindi":

        if affordable:

            status = (
                "इन मान्यताओं के आधार पर अनुमानित EMI "
                "आपकी वहनीय सीमा के अंदर है।"
            )

        else:

            status = (
                "इन मान्यताओं के आधार पर अनुमानित EMI "
                "आपकी वहनीय सीमा से अधिक है।"
            )

        return f"""
🏠 होम लोन वहनीयता

मासिक आय: {income}
घर की कीमत: {house_price}

अनुमानित डाउन पेमेंट: {down_payment}
अनुमानित लोन राशि: {loan_amount}

अनुमानित EMI: {emi}/माह
अनुशंसित अधिकतम EMI: {max_emi}/माह

{status}

⚠️ यह केवल एक अनुमान है।
वास्तविक लोन स्वीकृति बैंक की ब्याज दर,
अवधि, क्रेडिट प्रोफाइल, मौजूदा EMI और
अन्य पात्रता मानदंडों पर निर्भर करती है।
""".strip()


    # ========================================================
    # KANNADA
    # ========================================================

    if language == "kannada":

        if affordable:

            status = (
                "ಈ ಅಂದಾಜಿನ ಆಧಾರದ ಮೇಲೆ EMI "
                "ನಿಮ್ಮ ಕೈಗೆಟುಕುವ ಮಿತಿಯೊಳಗಿದೆ."
            )

        else:

            status = (
                "ಈ ಅಂದಾಜಿನ ಆಧಾರದ ಮೇಲೆ EMI "
                "ನಿಮ್ಮ ಕೈಗೆಟುಕುವ ಮಿತಿಗಿಂತ ಹೆಚ್ಚಾಗಿದೆ."
            )

        return f"""
🏠 ಗೃಹ ಸಾಲದ ಕೈಗೆಟುಕುವಿಕೆ

ತಿಂಗಳ ಆದಾಯ: {income}
ಮನೆಯ ಬೆಲೆ: {house_price}

ಅಂದಾಜು ಡೌನ್ ಪೇಮೆಂಟ್: {down_payment}
ಅಂದಾಜು ಸಾಲದ ಮೊತ್ತ: {loan_amount}

ಅಂದಾಜು EMI: {emi}/ತಿಂಗಳು
ಶಿಫಾರಸು ಮಾಡಿದ ಗರಿಷ್ಠ EMI: {max_emi}/ತಿಂಗಳು

{status}

⚠️ ಇದು ಕೇವಲ ಅಂದಾಜು ಮಾತ್ರ.
ನಿಜವಾದ ಸಾಲದ ಅನುಮೋದನೆಯು ಬ್ಯಾಂಕಿನ ಬಡ್ಡಿದರ,
ಸಾಲದ ಅವಧಿ, ಕ್ರೆಡಿಟ್ ಪ್ರೊಫೈಲ್, ಈಗಿರುವ EMI
ಮತ್ತು ಇತರ ಅರ್ಹತಾ ಮಾನದಂಡಗಳ ಮೇಲೆ ಅವಲಂಬಿತವಾಗಿರುತ್ತದೆ.
""".strip()


    # ========================================================
    # TAMIL
    # ========================================================

    if language == "tamil":

        if affordable:

            status = (
                "இந்த மதிப்பீட்டின் அடிப்படையில் EMI "
                "உங்கள் கட்டுப்படுத்தக்கூடிய வரம்பிற்குள் உள்ளது."
            )

        else:

            status = (
                "இந்த மதிப்பீட்டின் அடிப்படையில் EMI "
                "உங்கள் கட்டுப்படுத்தக்கூடிய வரம்பை விட அதிகமாக உள்ளது."
            )

        return f"""
🏠 வீட்டு கடன் செலுத்தும் திறன்

மாத வருமானம்: {income}
வீட்டு விலை: {house_price}

மதிப்பிடப்பட்ட முன்பணம்: {down_payment}
மதிப்பிடப்பட்ட கடன் தொகை: {loan_amount}

மதிப்பிடப்பட்ட EMI: {emi}/மாதம்
பரிந்துரைக்கப்பட்ட அதிகபட்ச EMI: {max_emi}/மாதம்

{status}

⚠️ இது ஒரு மதிப்பீடு மட்டுமே.
உண்மையான கடன் ஒப்புதல் வட்டி விகிதம்,
கடன் காலம், கிரெடிட் சுயவிவரம், ஏற்கனவே உள்ள EMI
மற்றும் பிற தகுதி விதிமுறைகளைப் பொறுத்தது.
""".strip()


    # ========================================================
    # DEFAULT
    # ========================================================

    return home_affordability_response(
        calculation,
        "english"
    )


# ============================================================
# PERSONAL LOAN RESPONSE
# ============================================================

def personal_loan_response(
    calculation,
    language="english"
):

    if not calculation:

        return (
            "Please provide your monthly income and "
            "requested personal-loan amount."
        )

    income = calculation.get("monthly_income")

    loan_amount = calculation.get("loan_amount")

    emi = calculation.get("estimated_emi")

    max_emi = calculation.get("max_affordable_emi")

    rate = calculation.get(
        "annual_interest_rate",
        14
    )

    years = calculation.get(
        "tenure_years",
        5
    )

    affordable = calculation.get("affordable")


    # ========================================================
    # ENGLISH
    # ========================================================

    if language == "english":

        if affordable is True:

            status = (
                "Based on the assumed interest rate and tenure, "
                "the estimated EMI is within the affordability "
                "limit."
            )

            eligibility = (
                "This suggests the requested loan may be "
                "affordable under these assumptions."
            )

        elif affordable is False:

            status = (
                "Based on the assumed interest rate and tenure, "
                "the estimated EMI is above the affordability "
                "limit."
            )

            eligibility = (
                "You may need a lower loan amount, a longer "
                "tenure, or different loan terms."
            )

        else:

            status = (
                "Your income is required to determine "
                "the affordability estimate."
            )

            eligibility = ""


        return f"""
🏦 Personal Loan Affordability

Monthly income: {money(income)}
Requested loan: {money(loan_amount)}

Assumed interest rate: {rate}% per year
Assumed tenure: {years} years

Estimated EMI: {money(emi)}/month
Recommended maximum EMI: {money(max_emi)}/month

{status}

{eligibility}

⚠️ This is only an affordability estimate, not a loan approval.
Actual eligibility depends on the lender's interest rate,
credit profile, existing EMIs, employment/income verification,
loan tenure and other eligibility criteria.
""".strip()


    # ========================================================
    # HINDI
    # ========================================================

    if language == "hindi":

        if affordable is True:

            status = (
                "अनुमानित EMI आपकी वहनीय सीमा के अंदर है।"
            )

            eligibility = (
                "इन मान्यताओं के आधार पर यह लोन "
                "संभवतः वहनीय हो सकता है।"
            )

        elif affordable is False:

            status = (
                "अनुमानित EMI आपकी वहनीय सीमा से अधिक है।"
            )

            eligibility = (
                "आप कम लोन राशि या अलग लोन अवधि पर विचार कर सकते हैं।"
            )

        else:

            status = (
                "वहनीयता का अनुमान लगाने के लिए आपकी आय आवश्यक है।"
            )

            eligibility = ""


        return f"""
🏦 पर्सनल लोन वहनीयता

मासिक आय: {money(income)}
अनुरोधित लोन: {money(loan_amount)}

मान ली गई ब्याज दर: {rate}% प्रति वर्ष
मान ली गई अवधि: {years} वर्ष

अनुमानित EMI: {money(emi)}/माह
अनुशंसित अधिकतम EMI: {money(max_emi)}/माह

{status}

{eligibility}

⚠️ यह केवल एक अनुमान है, लोन की मंजूरी नहीं।
वास्तविक पात्रता ब्याज दर, क्रेडिट प्रोफाइल,
मौजूदा EMI, आय सत्यापन, लोन अवधि और
अन्य बैंक मानदंडों पर निर्भर करती है।
""".strip()


    # ========================================================
    # KANNADA
    # ========================================================

    if language == "kannada":

        if affordable is True:

            status = (
                "ಅಂದಾಜು EMI ನಿಮ್ಮ ಕೈಗೆಟುಕುವ ಮಿತಿಯೊಳಗಿದೆ."
            )

            eligibility = (
                "ಈ ಅಂದಾಜಿನ ಆಧಾರದ ಮೇಲೆ ಈ ಸಾಲವು "
                "ಕೈಗೆಟುಕುವ ಸಾಧ್ಯತೆ ಇದೆ."
            )

        elif affordable is False:

            status = (
                "ಅಂದಾಜು EMI ನಿಮ್ಮ ಕೈಗೆಟುಕುವ ಮಿತಿಗಿಂತ ಹೆಚ್ಚಾಗಿದೆ."
            )

            eligibility = (
                "ಕಡಿಮೆ ಸಾಲದ ಮೊತ್ತ ಅಥವಾ ಬೇರೆ ಸಾಲದ ಅವಧಿಯನ್ನು "
                "ಪರಿಗಣಿಸಬಹುದು."
            )

        else:

            status = (
                "ಕೈಗೆಟುಕುವಿಕೆಯ ಅಂದಾಜಿಗೆ ನಿಮ್ಮ ಆದಾಯ ಅಗತ್ಯವಿದೆ."
            )

            eligibility = ""


        return f"""
🏦 ವೈಯಕ್ತಿಕ ಸಾಲದ ಕೈಗೆಟುಕುವಿಕೆ

ತಿಂಗಳ ಆದಾಯ: {money(income)}
ಕೋರಿರುವ ಸಾಲದ ಮೊತ್ತ: {money(loan_amount)}

ಊಹಿಸಿದ ಬಡ್ಡಿದರ: ವರ್ಷಕ್ಕೆ {rate}%
ಊಹಿಸಿದ ಅವಧಿ: {years} ವರ್ಷಗಳು

ಅಂದಾಜು EMI: {money(emi)}/ತಿಂಗಳು
ಶಿಫಾರಸು ಮಾಡಿದ ಗರಿಷ್ಠ EMI: {money(max_emi)}/ತಿಂಗಳು

{status}

{eligibility}

⚠️ ಇದು ಕೇವಲ ಕೈಗೆಟುಕುವಿಕೆಯ ಅಂದಾಜು, ಸಾಲದ ಅನುಮೋದನೆ ಅಲ್ಲ.
ನಿಜವಾದ ಅರ್ಹತೆಯು ಬಡ್ಡಿದರ, ಕ್ರೆಡಿಟ್ ಪ್ರೊಫೈಲ್,
ಈಗಿರುವ EMIಗಳು, ಆದಾಯ ಪರಿಶೀಲನೆ, ಸಾಲದ ಅವಧಿ
ಮತ್ತು ಇತರ ಬ್ಯಾಂಕ್ ಮಾನದಂಡಗಳ ಮೇಲೆ ಅವಲಂಬಿತವಾಗಿರುತ್ತದೆ.
""".strip()


    # ========================================================
    # TAMIL
    # ========================================================

    if language == "tamil":

        if affordable is True:

            status = (
                "மதிப்பிடப்பட்ட EMI உங்கள் செலுத்தும் "
                "திறன் வரம்பிற்குள் உள்ளது."
            )

            eligibility = (
                "இந்த மதிப்பீட்டின் அடிப்படையில் இந்தக் கடன் "
                "செலுத்தக்கூடியதாக இருக்கலாம்."
            )

        elif affordable is False:

            status = (
                "மதிப்பிடப்பட்ட EMI உங்கள் செலுத்தும் "
                "திறன் வரம்பை விட அதிகமாக உள்ளது."
            )

            eligibility = (
                "குறைந்த கடன் தொகை அல்லது வேறு கடன் காலத்தை "
                "பரிசீலிக்கலாம்."
            )

        else:

            status = (
                "செலுத்தும் திறனை மதிப்பிட உங்கள் மாத வருமானம் தேவை."
            )

            eligibility = ""


        return f"""
🏦 தனிநபர் கடன் செலுத்தும் திறன்

மாத வருமானம்: {money(income)}
கோரப்பட்ட கடன்: {money(loan_amount)}

கருதப்பட்ட வட்டி விகிதம்: ஆண்டுக்கு {rate}%
கருதப்பட்ட காலம்: {years} ஆண்டுகள்

மதிப்பிடப்பட்ட EMI: {money(emi)}/மாதம்
பரிந்துரைக்கப்பட்ட அதிகபட்ச EMI: {money(max_emi)}/மாதம்

{status}

{eligibility}

⚠️ இது ஒரு செலுத்தும் திறன் மதிப்பீடு மட்டுமே; கடன் ஒப்புதல் அல்ல.
உண்மையான தகுதி வட்டி விகிதம், கிரெடிட் சுயவிவரம்,
ஏற்கனவே உள்ள EMIகள், வருமான சரிபார்ப்பு,
கடன் காலம் மற்றும் பிற வங்கி விதிமுறைகளைப் பொறுத்தது.
""".strip()


    # ========================================================
    # DEFAULT
    # ========================================================

    return personal_loan_response(
        calculation,
        "english"
    )


# ============================================================
# GENERAL INFORMATION RESPONSE
# ============================================================

def information_response(
    intent,
    language="english"
):

    responses = {

        "personal_loan": {
            "english": """
🏦 Personal Loan

A personal loan is generally an unsecured loan
that can be used for various personal expenses.

Key points:

• Usually does not require property collateral.
• Interest rates may be higher than secured loans.
• Eligibility depends on income and credit profile.
""".strip(),

            "hindi": """
🏦 पर्सनल लोन

पर्सनल लोन आमतौर पर एक असुरक्षित ऋण होता है,
जिसका उपयोग विभिन्न व्यक्तिगत खर्चों के लिए किया जा सकता है।

मुख्य बातें:

• आमतौर पर संपत्ति को गिरवी रखने की आवश्यकता नहीं होती।
• ब्याज दर सुरक्षित ऋणों से अधिक हो सकती है।
• पात्रता आय और क्रेडिट प्रोफाइल पर निर्भर करती है।
""".strip(),

            "kannada": """
🏦 ವೈಯಕ್ತಿಕ ಸಾಲ

ವೈಯಕ್ತಿಕ ಸಾಲವು ಸಾಮಾನ್ಯವಾಗಿ ವಿವಿಧ ವೈಯಕ್ತಿಕ
ಖರ್ಚುಗಳಿಗೆ ಬಳಸಬಹುದಾದ ಅಸುರಕ್ಷಿತ ಸಾಲವಾಗಿದೆ.

ಮುಖ್ಯ ಅಂಶಗಳು:

• ಸಾಮಾನ್ಯವಾಗಿ ಆಸ್ತಿಯನ್ನು ಅಡಮಾನ ಇಡುವ ಅಗತ್ಯವಿಲ್ಲ.
• ಸುರಕ್ಷಿತ ಸಾಲಗಳಿಗಿಂತ ಬಡ್ಡಿದರ ಹೆಚ್ಚಿರಬಹುದು.
• ಅರ್ಹತೆಯು ಆದಾಯ ಮತ್ತು ಕ್ರೆಡಿಟ್ ಪ್ರೊಫೈಲ್ ಮೇಲೆ ಅವಲಂಬಿತವಾಗಿರುತ್ತದೆ.
""".strip(),

            "tamil": """
🏦 தனிநபர் கடன்

தனிநபர் கடன் பொதுவாக பல்வேறு தனிப்பட்ட
செலவுகளுக்குப் பயன்படுத்தக்கூடிய பாதுகாப்பற்ற கடனாகும்.

முக்கிய அம்சங்கள்:

• பொதுவாக சொத்து அடமானம் தேவையில்லை.
• பாதுகாப்பான கடன்களை விட வட்டி அதிகமாக இருக்கலாம்.
• தகுதி வருமானம் மற்றும் கிரெடிட் சுயவிவரத்தைப் பொறுத்தது.
""".strip(),
        },


        "account_opening": {
            "english": """
🏦 Account Opening

You can open a bank account by completing
the bank's application and KYC requirements.

Typical requirements may include identity,
address and other KYC information.
""".strip(),
        },


        "kyc": {
            "english": """
🪪 KYC

KYC means Know Your Customer.

Banks use KYC information to verify a customer's
identity and comply with applicable regulations.
""".strip(),
        },


        "upi": {
            "english": """
💳 UPI

UPI allows customers to make bank-account-based
digital payments using a UPI-enabled application.
""".strip(),
        },


        "insurance": {
            "english": """
🛡️ Insurance

Insurance provides financial protection against
specified risks according to the policy terms.

Premiums, coverage and exclusions depend on the policy.
""".strip(),
        },


        "cards": {
            "english": """
💳 Cards

Banks may provide debit and credit cards.

If your card is blocked, lost or not working,
contact your bank through its official support channel.
""".strip(),
        },


        "investment": {
            "english": """
📈 Investment

Investment options can include deposits,
mutual funds, SIPs and other financial products.

The appropriate option depends on your goal,
time horizon and risk tolerance.
""".strip(),
        },
    }


    intent_responses = responses.get(intent)

    if not intent_responses:
        return None

    return (
        intent_responses.get(language)
        or intent_responses.get("english")
    )


# ============================================================
# UNKNOWN RESPONSE
# ============================================================

def unknown_response(language="english"):

    if language == "hindi":

        return (
            "मैं आपके प्रश्न को समझ नहीं पाया। "
            "कृपया लोन, SIP, FD, RD, KYC, UPI, "
            "बीमा, कार्ड या बैंक खाते के बारे में पूछें।"
        )

    if language == "kannada":

        return (
            "ನಿಮ್ಮ ಪ್ರಶ್ನೆಯನ್ನು ನಾನು ಗುರುತಿಸಲು ಸಾಧ್ಯವಾಗಲಿಲ್ಲ. "
            "ದಯವಿಟ್ಟು ಸಾಲ, SIP, FD, RD, KYC, UPI, "
            "ವಿಮೆ, ಕಾರ್ಡ್ ಅಥವಾ ಬ್ಯಾಂಕ್ ಖಾತೆಗಳ ಬಗ್ಗೆ ಕೇಳಿ."
        )

    if language == "tamil":

        return (
            "உங்கள் கேள்வியை என்னால் அடையாளம் காண முடியவில்லை. "
            "கடன், SIP, FD, RD, KYC, UPI, காப்பீடு, "
            "கார்டுகள் அல்லது வங்கி கணக்குகள் பற்றி கேளுங்கள்."
        )

    return (
        "I couldn't identify the exact banking service. "
        "Please ask about loans, SIP, FD, RD, KYC, "
        "UPI, insurance, cards or bank accounts."
    )