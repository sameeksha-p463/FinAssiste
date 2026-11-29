def recommend_product(intent, data=None):

    if intent == "home_loan":
        return "A Home Loan may be suitable if you are planning to purchase or construct a house."

    if intent == "personal_loan":
        return "A Personal Loan may be suitable for eligible personal expenses when collateral-free borrowing is required."

    if intent == "car_loan":
        return "A Car Loan may be suitable for financing a vehicle purchase."

    if intent == "sip":
        return "A SIP may be useful for disciplined periodic investing, subject to your goals and risk tolerance."

    if intent == "fd":
        return "An FD may be suitable if you prefer a fixed-tenure deposit structure."

    if intent == "rd":
        return "An RD may be suitable if you want to save a fixed amount periodically."

    if intent == "insurance":
        return "The appropriate insurance depends on the protection you need, your financial responsibilities and policy terms."

    if intent == "investment":
        return "The right investment depends on your goal, time horizon, liquidity needs and risk tolerance."

    return "I can provide information about the banking service you are asking about."