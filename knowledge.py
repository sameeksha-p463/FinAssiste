<<<<<<< HEAD
BANKING_KNOWLEDGE = {

    "home_loan": {
        "title": "Home Loan",
        "description": (
            "A home loan can be used to purchase, construct, "
            "or renovate a residential property."
        ),
        "points": [
            "Interest rate depends on the lender and customer profile.",
            "The borrower usually contributes a down payment.",
            "Loan tenure can affect the EMI significantly.",
            "Eligibility depends on income, existing obligations, credit profile and other factors.",
        ],
    },

    "personal_loan": {
        "title": "Personal Loan",
        "description": (
            "A personal loan is generally an unsecured loan "
            "that can be used for various personal expenses."
        ),
        "points": [
            "Usually does not require property collateral.",
            "Interest rates may be higher than secured loans.",
            "Eligibility depends on income and credit profile.",
        ],
    },

    "car_loan": {
        "title": "Car Loan",
        "description": (
            "A car loan helps finance the purchase of a new "
            "or used vehicle."
        ),
        "points": [
            "The vehicle generally acts as security for the loan.",
            "Down payment may be required.",
            "EMI depends on loan amount, interest rate and tenure.",
        ],
    },

    "sip": {
        "title": "SIP",
        "description": (
            "A Systematic Investment Plan allows an investor "
            "to invest a fixed amount periodically in a mutual fund."
        ),
        "points": [
            "Investment can be made monthly.",
            "Returns are market-linked.",
            "Actual returns are not guaranteed.",
        ],
    },

    "fd": {
        "title": "Fixed Deposit",
        "description": (
            "A fixed deposit allows money to be deposited "
            "for a specified period at a specified interest rate."
        ),
        "points": [
            "Interest rate depends on the institution and tenure.",
            "Maturity amount depends on the deposit and applicable rate.",
        ],
    },

    "rd": {
        "title": "Recurring Deposit",
        "description": (
            "A recurring deposit allows regular deposits, "
            "usually monthly, for a fixed tenure."
        ),
        "points": [
            "Useful for disciplined periodic savings.",
            "Interest depends on the institution and tenure.",
        ],
    },

    "kyc": {
        "title": "KYC",
        "description": (
            "KYC means Know Your Customer. It is used to "
            "verify customer identity and address."
        ),
        "points": [
            "Identity verification may be required.",
            "Address verification may be required.",
            "Requirements depend on the bank and applicable rules.",
        ],
    },

    "upi": {
        "title": "UPI",
        "description": (
            "UPI enables instant digital payments between "
            "supported bank accounts."
        ),
        "points": [
            "UPI can be used for payments and transfers.",
            "A UPI PIN is used to authorize transactions.",
            "Never share your UPI PIN with anyone.",
        ],
    },

    "insurance": {
        "title": "Insurance",
        "description": (
            "Insurance provides financial protection against "
            "specified risks in exchange for a premium."
        ),
        "points": [
            "Life insurance provides protection related to life risk.",
            "Health insurance can help cover eligible medical expenses.",
            "Policy terms and exclusions should be reviewed carefully.",
        ],
    },

    "cards": {
        "title": "Cards",
        "description": (
            "Debit and credit cards can be used for payments "
            "and other supported transactions."
        ),
        "points": [
            "Debit cards generally use funds available in the account.",
            "Credit cards provide a credit facility subject to terms.",
            "Never share your card PIN or OTP.",
        ],
    },

    "account_opening": {
        "title": "Account Opening",
        "description": (
            "A bank account can generally be opened after "
            "completing the required application and verification process."
        ),
        "points": [
            "KYC verification is generally required.",
            "Documents and eligibility depend on the account type and bank.",
        ],
    },

    "account_closing": {
        "title": "Account Closing",
        "description": (
            "An account can generally be closed by following "
            "the bank's account closure process."
        ),
        "points": [
            "Outstanding dues should generally be cleared.",
            "The bank may require a closure request and verification.",
        ],
    },

    "investment": {
        "title": "Investment",
        "description": (
            "Investment options have different levels of risk, "
            "liquidity and potential returns."
        ),
        "points": [
            "Choose investments based on goals and time horizon.",
            "Market-linked investments can lose value.",
            "Diversification can help manage concentration risk.",
        ],
    },
}


def get_knowledge(intent):

    return BANKING_KNOWLEDGE.get(
        intent,
        {
            "title": "Banking",
            "description": "I can help with common banking and financial questions.",
            "points": [],
        },
=======
BANKING_KNOWLEDGE = {

    "home_loan": {
        "title": "Home Loan",
        "description": (
            "A home loan can be used to purchase, construct, "
            "or renovate a residential property."
        ),
        "points": [
            "Interest rate depends on the lender and customer profile.",
            "The borrower usually contributes a down payment.",
            "Loan tenure can affect the EMI significantly.",
            "Eligibility depends on income, existing obligations, credit profile and other factors.",
        ],
    },

    "personal_loan": {
        "title": "Personal Loan",
        "description": (
            "A personal loan is generally an unsecured loan "
            "that can be used for various personal expenses."
        ),
        "points": [
            "Usually does not require property collateral.",
            "Interest rates may be higher than secured loans.",
            "Eligibility depends on income and credit profile.",
        ],
    },

    "car_loan": {
        "title": "Car Loan",
        "description": (
            "A car loan helps finance the purchase of a new "
            "or used vehicle."
        ),
        "points": [
            "The vehicle generally acts as security for the loan.",
            "Down payment may be required.",
            "EMI depends on loan amount, interest rate and tenure.",
        ],
    },

    "sip": {
        "title": "SIP",
        "description": (
            "A Systematic Investment Plan allows an investor "
            "to invest a fixed amount periodically in a mutual fund."
        ),
        "points": [
            "Investment can be made monthly.",
            "Returns are market-linked.",
            "Actual returns are not guaranteed.",
        ],
    },

    "fd": {
        "title": "Fixed Deposit",
        "description": (
            "A fixed deposit allows money to be deposited "
            "for a specified period at a specified interest rate."
        ),
        "points": [
            "Interest rate depends on the institution and tenure.",
            "Maturity amount depends on the deposit and applicable rate.",
        ],
    },

    "rd": {
        "title": "Recurring Deposit",
        "description": (
            "A recurring deposit allows regular deposits, "
            "usually monthly, for a fixed tenure."
        ),
        "points": [
            "Useful for disciplined periodic savings.",
            "Interest depends on the institution and tenure.",
        ],
    },

    "kyc": {
        "title": "KYC",
        "description": (
            "KYC means Know Your Customer. It is used to "
            "verify customer identity and address."
        ),
        "points": [
            "Identity verification may be required.",
            "Address verification may be required.",
            "Requirements depend on the bank and applicable rules.",
        ],
    },

    "upi": {
        "title": "UPI",
        "description": (
            "UPI enables instant digital payments between "
            "supported bank accounts."
        ),
        "points": [
            "UPI can be used for payments and transfers.",
            "A UPI PIN is used to authorize transactions.",
            "Never share your UPI PIN with anyone.",
        ],
    },

    "insurance": {
        "title": "Insurance",
        "description": (
            "Insurance provides financial protection against "
            "specified risks in exchange for a premium."
        ),
        "points": [
            "Life insurance provides protection related to life risk.",
            "Health insurance can help cover eligible medical expenses.",
            "Policy terms and exclusions should be reviewed carefully.",
        ],
    },

    "cards": {
        "title": "Cards",
        "description": (
            "Debit and credit cards can be used for payments "
            "and other supported transactions."
        ),
        "points": [
            "Debit cards generally use funds available in the account.",
            "Credit cards provide a credit facility subject to terms.",
            "Never share your card PIN or OTP.",
        ],
    },

    "account_opening": {
        "title": "Account Opening",
        "description": (
            "A bank account can generally be opened after "
            "completing the required application and verification process."
        ),
        "points": [
            "KYC verification is generally required.",
            "Documents and eligibility depend on the account type and bank.",
        ],
    },

    "account_closing": {
        "title": "Account Closing",
        "description": (
            "An account can generally be closed by following "
            "the bank's account closure process."
        ),
        "points": [
            "Outstanding dues should generally be cleared.",
            "The bank may require a closure request and verification.",
        ],
    },

    "investment": {
        "title": "Investment",
        "description": (
            "Investment options have different levels of risk, "
            "liquidity and potential returns."
        ),
        "points": [
            "Choose investments based on goals and time horizon.",
            "Market-linked investments can lose value.",
            "Diversification can help manage concentration risk.",
        ],
    },
}


def get_knowledge(intent):

    return BANKING_KNOWLEDGE.get(
        intent,
        {
            "title": "Banking",
            "description": "I can help with common banking and financial questions.",
            "points": [],
        },
>>>>>>> 6010b9c2d18ee6e7748d94955d63ba7ffaac7523
    )