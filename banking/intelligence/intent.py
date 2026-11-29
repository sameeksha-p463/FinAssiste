import re


# ============================================================
# TEXT NORMALIZATION
# ============================================================

def normalize_text(text):
    if not text:
        return ""

    text = str(text).lower().strip()
    text = re.sub(r"\s+", " ", text)

    return text


# ============================================================
# MONEY DETECTION
# ============================================================

def contains_money(text):
    text = normalize_text(text)

    money_patterns = [

        # Indian currency
        r"₹\s*\d[\d,]*(?:\.\d+)?",
        r"rs\.?\s*\d[\d,]*(?:\.\d+)?",
        r"inr\s*\d[\d,]*(?:\.\d+)?",

        # Lakh
        r"\d+(?:\.\d+)?\s*lakh",
        r"\d+(?:\.\d+)?\s*lakhs",
        r"\d+(?:\.\d+)?\s*lac",
        r"\d+(?:\.\d+)?\s*lacs",

        # Crore
        r"\d+(?:\.\d+)?\s*crore",
        r"\d+(?:\.\d+)?\s*crores",
        r"\d+(?:\.\d+)?\s*cr",

        # Plain numbers
        r"\b\d[\d,]*(?:\.\d+)?\b",

        # Hindi
        r"\d+(?:\.\d+)?\s*लाख",
        r"\d+(?:\.\d+)?\s*लाखों",
        r"\d+(?:\.\d+)?\s*करोड़",
        r"\d+(?:\.\d+)?\s*करोड़",
        r"\d+(?:\.\d+)?\s*रुपये",
        r"\d+(?:\.\d+)?\s*रुपए",

        # Kannada
        r"\d+(?:\.\d+)?\s*ಲಕ್ಷ",
        r"\d+(?:\.\d+)?\s*ಲಕ್ಷಗಳು",
        r"\d+(?:\.\d+)?\s*ರೂಪಾಯಿ",
        r"\d+(?:\.\d+)?\s*ರೂಪಾಯಿಗಳು",

        # Tamil
        r"\d+(?:\.\d+)?\s*லட்சம்",
        r"\d+(?:\.\d+)?\s*லட்ச",
        r"\d+(?:\.\d+)?\s*ரூபாய்",

        # Telugu
        r"\d+(?:\.\d+)?\s*లక్ష",
        r"\d+(?:\.\d+)?\s*లక్షలు",
        r"\d+(?:\.\d+)?\s*రూపాయలు",

        # Malayalam
        r"\d+(?:\.\d+)?\s*ലക്ഷം",
        r"\d+(?:\.\d+)?\s*രൂപ",

        # Punjabi
        r"\d+(?:\.\d+)?\s*ਲੱਖ",
        r"\d+(?:\.\d+)?\s*ਲੱਖਾਂ",
        r"\d+(?:\.\d+)?\s*ਰੁਪਏ",
    ]

    for pattern in money_patterns:
        if re.search(pattern, text, re.IGNORECASE):
            return True

    return False


# ============================================================
# INTENT KEYWORDS
# ============================================================

INTENT_KEYWORDS = {

    # ========================================================
    # HOME LOAN
    # ========================================================

    "home_loan": [

        "home loan",
        "house loan",
        "housing loan",
        "buy a house",
        "buy a home",
        "house purchase",
        "home purchase",
        "loan for house",
        "loan to buy house",
        "loan for home",
        "loan to buy a house",
        "loan to buy a home",

        # Hindi
        "होम लोन",
        "होम लोन चाहिए",
        "घर का लोन",
        "घर के लिए लोन",
        "घर खरीदने के लिए लोन",
        "घर खरीदने का लोन",
        "गृह ऋण",

        # Kannada
        "ಮನೆ ಸಾಲ",
        "ಗೃಹ ಸಾಲ",
        "ಮನೆ ಖರೀದಿಸಲು ಸಾಲ",
        "ಮನೆಗಾಗಿ ಸಾಲ",
        "ಮನೆ ಖರೀದಿ ಸಾಲ",

        # Tamil
        "வீட்டு கடன்",
        "வீட்டுக் கடன்",
        "வீடு வாங்க கடன்",
        "வீடு வாங்குவதற்கான கடன்",

        # Telugu
        "గృహ రుణం",
        "ఇంటి రుణం",
        "ఇల్లు కొనడానికి రుణం",

        # Malayalam
        "ഭവന വായ്പ",
        "വീട് വായ്പ",
        "വീട് വാങ്ങാൻ വായ്പ",

        # Punjabi
        "ਘਰ ਦਾ ਕਰਜ਼ਾ",
        "ਘਰ ਲਈ ਕਰਜ਼ਾ",
        "ਘਰ ਖਰੀਦਣ ਲਈ ਕਰਜ਼ਾ",
    ],


    # ========================================================
    # PERSONAL LOAN
    # ========================================================

    "personal_loan": [

        "personal loan",
        "personal loans",
        "personal finance",
        "personal borrowing",
        "loan for personal use",
        "loan for personal expense",
        "loan for personal expenses",
        "need a personal loan",
        "want a personal loan",
        "i need a personal loan",
        "i want a personal loan",
        "need personal loan",
        "want personal loan",
        "i want to borrow",
        "i need to borrow",
        "want to borrow",
        "need to borrow",
        "i want to borrow money",
        "i need to borrow money",
        "want to borrow money",
        "need to borrow money",
        "borrow money",
        "borrow funds",
        "borrow cash",
        "i need money",
        "i need funds",
        "i want money",
        "i want funds",
        "need money for personal expense",
        "need money for personal expenses",
        "need funds for personal expense",
        "need funds for personal expenses",
        "for personal expense",
        "for personal expenses",
        "for a personal expense",
        "for my personal expense",
        "for my personal expenses",
        "money for wedding",
        "funds for wedding",
        "wedding expense",
        "wedding expenses",
        "medical expense",
        "medical expenses",
        "emergency expense",
        "emergency expenses",
        "education expense",
        "education expenses",
        "home renovation",
        "home renovation expense",
        "debt repayment",
        "repay my debt",

        # Hindi
        "पर्सनल लोन",
        "पर्सनल लोन चाहिए",
        "व्यक्तिगत ऋण",
        "व्यक्तिगत लोन",
        "मुझे पर्सनल लोन चाहिए",
        "मुझे व्यक्तिगत ऋण चाहिए",
        "मुझे पैसे उधार चाहिए",
        "मुझे पैसे उधार लेने हैं",
        "मुझे पैसे चाहिए",
        "मुझे धन चाहिए",
        "उधार लेना है",
        "व्यक्तिगत खर्च",
        "व्यक्तिगत खर्च के लिए",
        "निजी खर्च",
        "निजी खर्च के लिए",

        # Kannada
        "ವೈಯಕ್ತಿಕ ಸಾಲ",
        "ಪರ್ಸನಲ್ ಲೋನ್",
        "ಪರ್ಸನಲ್ ಸಾಲ",
        "ನನಗೆ ವೈಯಕ್ತಿಕ ಸಾಲ ಬೇಕು",
        "ನನಗೆ ಪರ್ಸನಲ್ ಲೋನ್ ಬೇಕು",
        "ನನಗೆ ಹಣ ಬೇಕು",
        "ನನಗೆ ಹಣ ಸಾಲವಾಗಿ ಬೇಕು",
        "ನನಗೆ ಹಣ ಸಾಲ ಬೇಕು",
        "ಹಣವನ್ನು ಸಾಲವಾಗಿ ಪಡೆಯಬೇಕು",
        "ಸಾಲವಾಗಿ ಹಣ ಬೇಕು",
        "ವೈಯಕ್ತಿಕ ಖರ್ಚು",
        "ವೈಯಕ್ತಿಕ ಖರ್ಚಿಗಾಗಿ",
        "ವೈಯಕ್ತಿಕ ವೆಚ್ಚ",
        "ವೈಯಕ್ತಿಕ ವೆಚ್ಚಕ್ಕಾಗಿ",

        # Tamil
        "தனிநபர் கடன்",
        "தனிப்பட்ட கடன்",
        "பர்சனல் லோன்",
        "எனக்கு தனிநபர் கடன் வேண்டும்",
        "எனக்கு தனிப்பட்ட கடன் வேண்டும்",
        "எனக்கு பணம் வேண்டும்",
        "எனக்கு கடன் பணம் வேண்டும்",
        "பணம் கடன் வேண்டும்",
        "கடன் வாங்க வேண்டும்",
        "தனிப்பட்ட செலவு",
        "தனிப்பட்ட செலவுக்காக",
        "தனிநபர் செலவு",

        # Telugu
        "వ్యక్తిగత రుణం",
        "పర్సనల్ లోన్",
        "నాకు వ్యక్తిగత రుణం కావాలి",
        "నాకు పర్సనల్ లోన్ కావాలి",
        "నాకు డబ్బు కావాలి",
        "నాకు అప్పుగా డబ్బు కావాలి",
        "డబ్బు అప్పుగా కావాలి",
        "వ్యక్తిగత ఖర్చు",
        "వ్యక్తిగత ఖర్చుల కోసం",

        # Malayalam
        "വ്യക്തിഗത വായ്പ",
        "പേഴ്സണൽ ലോൺ",
        "എനിക്ക് വ്യക്തിഗത വായ്പ വേണം",
        "എനിക്ക് പേഴ്സണൽ ലോൺ വേണം",
        "എനിക്ക് പണം വേണം",
        "എനിക്ക് കടമായി പണം വേണം",
        "പണം കടമായി വേണം",
        "വ്യക്തിഗത ചെലവ്",
        "വ്യക്തിഗത ചെലവിനായി",

        # Punjabi
        "ਨਿੱਜੀ ਕਰਜ਼ਾ",
        "ਪਰਸਨਲ ਲੋਨ",
        "ਮੈਨੂੰ ਨਿੱਜੀ ਕਰਜ਼ਾ ਚਾਹੀਦਾ ਹੈ",
        "ਮੈਨੂੰ ਪਰਸਨਲ ਲੋਨ ਚਾਹੀਦਾ ਹੈ",
        "ਮੈਨੂੰ ਪੈਸੇ ਚਾਹੀਦੇ ਹਨ",
        "ਮੈਨੂੰ ਉਧਾਰ ਪੈਸੇ ਚਾਹੀਦੇ ਹਨ",
        "ਉਧਾਰ ਪੈਸੇ ਚਾਹੀਦੇ ਹਨ",
        "ਨਿੱਜੀ ਖਰਚਾ",
        "ਨਿੱਜੀ ਖਰਚੇ ਲਈ",
    ],


    # ========================================================
    # CAR / VEHICLE LOAN
    # ========================================================

    "car_loan": [

        # English
        "car loan",
        "vehicle loan",
        "auto loan",
        "loan for car",
        "loan to buy a car",
        "loan to buy car",
        "car finance",
        "vehicle finance",
        "car loan affordability",
        "car loan eligibility",
        "car loan emi",
        "can i afford a car loan",
        "can i afford the car",
        "can i afford this car",
        "afford a car",
        "afford the car",

        # Hindi
        "कार लोन",
        "कार ऋण",
        "गाड़ी के लिए लोन",
        "वाहन ऋण",
        "कार खरीदने के लिए लोन",

        # Kannada
        "ಕಾರು ಸಾಲ",
        "ವಾಹನ ಸಾಲ",
        "ಕಾರು ಖರೀದಿಸಲು ಸಾಲ",

        # Tamil
        "கார் கடன்",
        "வாகன கடன்",
        "கார் வாங்க கடன்",

        # Telugu
        "కారు రుణం",
        "వాహన రుణం",
        "కారు కొనడానికి రుణం",

        # Malayalam
        "കാർ ലോൺ",
        "വാഹന വായ്പ",

        # Punjabi
        "ਕਾਰ ਲੋਨ",
        "ਵਾਹਨ ਕਰਜ਼ਾ",
    ],


    # ========================================================
    # SIP
    # ========================================================

    "sip": [

        "sip",
        "systematic investment plan",
        "systematic investment",
        "monthly sip",
        "start sip",
        "invest through sip",
        "invest in sip",
        "invest in a sip",
        "monthly investment in sip",

        # Hindi
        "एसआईपी",
        "एसआईपी में निवेश",
        "मासिक एसआईपी",
        "सिप में निवेश",

        # Kannada
        "ಎಸ್ ಐ ಪಿ",
        "ಎಸ್‌ಐಪಿ",
        "ಸಿಪ್",
        "sip ನಲ್ಲಿ ಹೂಡಿಕೆ",

        # Tamil
        "எஸ்ஐபி",
        "sip முதலீடு",

        # Telugu
        "ఎస్ఐపి",
        "sip పెట్టుబడి",

        # Malayalam
        "എസ്ഐപി",
        "sip നിക്ഷേപം",

        # Punjabi
        "ਐਸਆਈਪੀ",
        "sip ਨਿਵੇਸ਼",
    ],


    # ========================================================
    # FIXED DEPOSIT
    # ========================================================

    "fd": [

        "fixed deposit",
        "fixed deposits",
        "fd",
        "fixed deposit account",
        "open fd",
        "start fd",

        # Hindi
        "फिक्स्ड डिपॉजिट",
        "फिक्स्ड डिपॉजिट खाता",
        "सावधि जमा",
        "एफडी",

        # Kannada
        "ಫಿಕ್ಸ್ಡ್ ಡೆಪಾಸಿಟ್",
        "ಸ್ಥಿರ ಠೇವಣಿ",
        "ಎಫ್‌ಡಿ",
        "ಎಫ್ಡಿ",

        # Tamil
        "நிலையான வைப்பு",
        "நிலையான வைப்புத்தொகை",
        "எஃப்டி",

        # Telugu
        "ఫిక్స్డ్ డిపాజిట్",
        "స్థిర డిపాజిట్",
        "ఎఫ్‌డి",

        # Malayalam
        "ഫിക്സഡ് ഡെപ്പോസിറ്റ്",
        "സ്ഥിര നിക്ഷേപം",
        "എഫ്ഡി",

        # Punjabi
        "ਫਿਕਸਡ ਡਿਪਾਜ਼ਿਟ",
        "ਸਥਿਰ ਜਮ੍ਹਾਂ",
        "ਐਫਡੀ",
    ],


    # ========================================================
    # RECURRING DEPOSIT
    # ========================================================

    "rd": [

        "recurring deposit",
        "recurring deposits",
        "rd",
        "open rd",
        "start rd",
        "monthly recurring deposit",

        # Hindi
        "रिकरिंग डिपॉजिट",
        "आवर्ती जमा",
        "आरडी",

        # Kannada
        "ಆವರ್ತಿತ ಠೇವಣಿ",
        "ಆರ್‌ಡಿ",
        "ಎರಡಿ",
        "ಮಾಸಿಕ ಠೇವಣಿ",

        # Tamil
        "தொடர் வைப்பு",
        "தொடர் வைப்புத்தொகை",
        "ஆர்டி",

        # Telugu
        "రికరింగ్ డిపాజిట్",
        "పునరావృత డిపాజిట్",
        "ఆర్డీ",

        # Malayalam
        "ആവർത്തന നിക്ഷേപം",
        "റിക്കറിംഗ് ഡെപ്പോസിറ്റ്",
        "ആർഡി",

        # Punjabi
        "ਰੀਕਰਿੰਗ ਡਿਪਾਜ਼ਿਟ",
        "ਆਰਡੀ",
    ],


    # ========================================================
    # ACCOUNT OPENING
    # ========================================================

    "account_opening": [

        "open account",
        "open an account",
        "open a account",
        "opening account",
        "account opening",
        "open savings account",
        "open a savings account",
        "open an savings account",
        "savings account opening",
        "new account",
        "create account",
        "create an account",
        "create a savings account",
        "want to open account",
        "want to open an account",
        "want to open a savings account",
        "i want to open a savings account",
        "i want to open an account",
        "i need to open a savings account",
        "i need a new account",
        "how to open account",
        "how to open an account",
        "how to open a savings account",
        "documents for account opening",
        "documents required to open account",

        # Hindi
        "खाता खोलना",
        "खाता खोलना चाहता",
        "खाता खोलना चाहती",
        "खाता खोलना है",
        "खाता खोलना चाहता हूँ",
        "खाता खोलना चाहती हूँ",
        "बचत खाता",
        "बचत खाता खोलना",
        "बचत खाता खोलना है",
        "सेविंग अकाउंट",
        "सेविंग अकाउंट खोलना",
        "नया बैंक खाता",

        # Kannada
        "ಖಾತೆ ತೆರೆಯಬೇಕು",
        "ಖಾತೆ ತೆರೆಯಲು",
        "ಖಾತೆ ತೆರೆಯುವುದು",
        "ಹೊಸ ಖಾತೆ",
        "ಹೊಸ ಬ್ಯಾಂಕ್ ಖಾತೆ",
        "ಉಳಿತಾಯ ಖಾತೆ",
        "ಉಳಿತಾಯ ಖಾತೆ ತೆರೆಯಬೇಕು",
        "ಉಳಿತಾಯ ಖಾತೆ ತೆರೆಯಲು",
        "ಸೇವಿಂಗ್ಸ್ ಖಾತೆ",
        "ಸೇವಿಂಗ್ಸ್ ಖಾತೆ ತೆರೆಯಬೇಕು",

        # Tamil
        "கணக்கு திறக்க",
        "கணக்கு திறக்க வேண்டும்",
        "புதிய கணக்கு",
        "புதிய வங்கி கணக்கு",
        "சேமிப்பு கணக்கு",
        "சேமிப்பு கணக்கு திறக்க",
        "சேமிப்பு கணக்கு திறக்க வேண்டும்",

        # Telugu
        "ఖాతా తెరవాలి",
        "ఖాతా తెరవడానికి",
        "కొత్త ఖాతా",
        "కొత్త బ్యాంక్ ఖాతా",
        "సేవింగ్స్ ఖాతా",
        "సేవింగ్స్ ఖాతా తెరవాలి",

        # Malayalam
        "അക്കൗണ്ട് തുറക്കണം",
        "അക്കൗണ്ട് തുറക്കാൻ",
        "പുതിയ അക്കൗണ്ട്",
        "പുതിയ ബാങ്ക് അക്കൗണ്ട്",
        "സേവിംഗ്സ് അക്കൗണ്ട്",
        "സേവിംഗ്സ് അക്കൗണ്ട് തുറക്കണം",

        # Punjabi
        "ਖਾਤਾ ਖੋਲ੍ਹਣਾ",
        "ਖਾਤਾ ਖੋਲ੍ਹਣਾ ਹੈ",
        "ਨਵਾਂ ਖਾਤਾ",
        "ਨਵਾਂ ਬੈਂਕ ਖਾਤਾ",
        "ਬਚਤ ਖਾਤਾ",
        "ਬਚਤ ਖਾਤਾ ਖੋਲ੍ਹਣਾ",
        "ਬਚਤ ਖਾਤਾ ਖੋਲ੍ਹਣਾ ਹੈ",
    ],


    # ========================================================
    # ACCOUNT CLOSING
    # ========================================================

    "account_closing": [

        "close account",
        "close my account",
        "close bank account",
        "closing account",
        "account closure",
        "terminate account",

        # Hindi
        "खाता बंद करना",
        "खाता बंद करना है",
        "बैंक खाता बंद",

        # Kannada
        "ಖಾತೆ ಮುಚ್ಚಬೇಕು",
        "ಖಾತೆ ಮುಚ್ಚಲು",
        "ಬ್ಯಾಂಕ್ ಖಾತೆ ಮುಚ್ಚಬೇಕು",

        # Tamil
        "கணக்கை மூட",
        "கணக்கை மூட வேண்டும்",
        "வங்கி கணக்கை மூட",

        # Telugu
        "ఖాతా మూసివేయాలి",
        "బ్యాంక్ ఖాతా మూసివేయాలి",

        # Malayalam
        "അക്കൗണ്ട് അടയ്ക്കണം",
        "ബാങ്ക് അക്കൗണ്ട് അടയ്ക്കണം",

        # Punjabi
        "ਖਾਤਾ ਬੰਦ ਕਰਨਾ",
        "ਖਾਤਾ ਬੰਦ ਕਰਨਾ ਹੈ",
    ],


    # ========================================================
    # KYC
    # ========================================================

    "kyc": [

        "kyc",
        "know your customer",
        "kyc update",
        "kyc verification",
        "kyc documents",
        "update kyc",

        # Hindi
        "केवाईसी",
        "केवाईसी अपडेट",
        "केवाईसी दस्तावेज",

        # Kannada
        "ಕೆವೈಸಿ",
        "ಕೆವೈಸಿ ಅಪ್ಡೇಟ್",
        "ಕೆವೈಸಿ ದಾಖಲೆಗಳು",

        # Tamil
        "கேஒய்சி",
        "kyc புதுப்பிப்பு",

        # Telugu
        "కెవైసి",
        "kyc అప్డేట్",

        # Malayalam
        "കെവൈസി",
        "kyc അപ്ഡേറ്റ്",

        # Punjabi
        "ਕੇਵਾਈਸੀ",
        "kyc ਅਪਡੇਟ",
    ],


    # ========================================================
    # UPI
    # ========================================================

    "upi": [

        "upi",
        "upi payment",
        "upi transaction",
        "upi not working",
        "upi failed",
        "upi issue",

        # Hindi
        "यूपीआई",
        "यूपीआई भुगतान",
        "यूपीआई काम नहीं कर रहा",

        # Kannada
        "ಯುಪಿಐ",
        "ಯುಪಿಐ ಪಾವತಿ",
        "ಯುಪಿಐ ಕೆಲಸ ಮಾಡುತ್ತಿಲ್ಲ",

        # Tamil
        "யுபிஐ",
        "upi பணம்",
        "upi வேலை செய்யவில்லை",

        # Telugu
        "యుపిఐ",
        "upi చెల్లింపు",

        # Malayalam
        "യുപിഐ",
        "upi പേയ്മെന്റ്",

        # Punjabi
        "ਯੂਪੀਆਈ",
        "upi ਭੁਗਤਾਨ",
    ],


    # ========================================================
    # INSURANCE
    # ========================================================

    "insurance": [

        "insurance",
        "life insurance",
        "health insurance",
        "insurance policy",
        "insurance premium",
        "buy insurance",

        # Hindi
        "बीमा",
        "जीवन बीमा",
        "स्वास्थ्य बीमा",
        "बीमा पॉलिसी",

        # Kannada
        "ವಿಮೆ",
        "ಜೀವ ವಿಮೆ",
        "ಆರೋಗ್ಯ ವಿಮೆ",
        "ವಿಮೆ ಪಾಲಿಸಿ",

        # Tamil
        "காப்பீடு",
        "ஆயுள் காப்பீடு",
        "மருத்துவ காப்பீடு",

        # Telugu
        "బీమా",
        "జీవిత బీమా",
        "ఆరోగ్య బీమా",

        # Malayalam
        "ഇൻഷുറൻസ്",
        "ലൈഫ് ഇൻഷുറൻസ്",
        "ആരോഗ്യ ഇൻഷുറൻസ്",

        # Punjabi
        "ਬੀਮਾ",
        "ਜੀਵਨ ਬੀਮਾ",
        "ਸਿਹਤ ਬੀਮਾ",
    ],


    # ========================================================
    # CARDS
    # ========================================================

    "cards": [

        # English
        "credit card",
        "credit cards",
        "debit card",
        "debit cards",
        "apply for credit card",
        "apply for a credit card",
        "credit card application",
        "credit card apply",
        "how to apply for credit card",
        "how can i apply for a credit card",
        "want a credit card",
        "need a credit card",
        "get a credit card",
        "credit card eligibility",
        "credit card limit",
        "credit card fees",
        "credit card documents",
        "credit card issue",
        "debit card issue",
        "card not working",
        "card blocked",
        "lost card",
        "new card",

        # Hindi
        "क्रेडिट कार्ड",
        "डेबिट कार्ड",
        "कार्ड काम नहीं कर रहा",
        "कार्ड ब्लॉक",

        # Kannada
        "ಕ್ರೆಡಿಟ್ ಕಾರ್ಡ್",
        "ಡೆಬಿಟ್ ಕಾರ್ಡ್",
        "ಕಾರ್ಡ್ ಕೆಲಸ ಮಾಡುತ್ತಿಲ್ಲ",
        "ಕಾರ್ಡ್ ಬ್ಲಾಕ್",

        # Tamil
        "கிரெடிட் கார்டு",
        "டெபிட் கார்டு",
        "கார்டு வேலை செய்யவில்லை",

        # Telugu
        "క్రెడిట్ కార్డు",
        "డెబిట్ కార్డు",
        "కార్డు పని చేయడం లేదు",

        # Malayalam
        "ക്രെഡിറ്റ് കാർഡ്",
        "ഡെബിറ്റ് കാർഡ്",
        "കാർഡ് പ്രവർത്തിക്കുന്നില്ല",

        # Punjabi
        "ਕ੍ਰੈਡਿਟ ਕਾਰਡ",
        "ਡੈਬਿਟ ਕਾਰਡ",
        "ਕਾਰਡ ਕੰਮ ਨਹੀਂ ਕਰ ਰਿਹਾ",
    ],


    # ========================================================
    # INVESTMENT
    # ========================================================

    "investment": [

        "investment",
        "invest money",
        "where should i invest",
        "investment plan",
        "best investment",
        "invest my money",

        # Hindi
        "निवेश",
        "पैसा निवेश",
        "निवेश योजना",
        "कहां निवेश करें",

        # Kannada
        "ಹೂಡಿಕೆ",
        "ಹಣ ಹೂಡಿಕೆ",
        "ಹೂಡಿಕೆ ಯೋಜನೆ",
        "ಎಲ್ಲಿ ಹೂಡಿಕೆ ಮಾಡಬೇಕು",

        # Tamil
        "முதலீடு",
        "பணத்தை முதலீடு",
        "முதலீட்டு திட்டம்",

        # Telugu
        "పెట్టుబడి",
        "డబ్బు పెట్టుబడి",
        "పెట్టుబడి పథకం",

        # Malayalam
        "നിക്ഷേപം",
        "പണം നിക്ഷേപിക്കുക",
        "നിക്ഷേപ പദ്ധതി",

        # Punjabi
        "ਨਿਵੇਸ਼",
        "ਪੈਸਾ ਨਿਵੇਸ਼",
        "ਨਿਵੇਸ਼ ਯੋਜਨਾ",
    ],
}


# ============================================================
# HOME LOAN AFFORDABILITY
# ============================================================

def is_home_loan_affordability(text):
    text = normalize_text(text)

    # Home / house words
    home_words = [
        "home loan",
        "house loan",
        "housing loan",
        "house",
        "home",
        "property",
        "flat",
        "apartment",

        # Hindi
        "घर",
        "मकान",
        "होम लोन",
        "गृह ऋण",

        # Kannada
        "ಮನೆ",
        "ಮನೆಯ",
        "ಮನೆ ಸಾಲ",
        "ಗೃಹ ಸಾಲ",

        # Tamil
        "வீடு",
        "வீட்டின்",
        "வீட்டு கடன்",

        # Telugu
        "ఇల్లు",
        "ఇంటి",
        "గృహ రుణం",

        # Malayalam
        "വീട്",
        "വീടിന്റെ",
        "ഭവന വായ്പ",

        # Punjabi
        "ਘਰ",
        "ਮਕਾਨ",
        "ਘਰ ਦਾ ਕਰਜ਼ਾ",
    ]

    affordability_words = [
        "can i afford",
        "afford",
        "affordable",
        "can i buy",
        "can i purchase",
        "is it affordable",
        "eligibility",
        "eligible",
        "emi",

        # Hindi
        "क्या मैं खरीद सकता",
        "क्या मैं खरीद सकती",
        "क्या मैं इसे खरीद सकता",
        "क्या मैं इसे खरीद सकती",

        # Kannada
        "ಖರೀದಿಸಬಹುದೇ",

        # Tamil
        "வாங்க முடியுமா",

        # Telugu
        "కొనగలనా",

        # Malayalam
        "വാങ്ങാൻ കഴിയുമോ",

        # Punjabi
        "ਕੀ ਮੈਂ ਖਰੀਦ ਸਕਦਾ",
        "ਕੀ ਮੈਂ ਖਰੀਦ ਸਕਦੀ",
    ]

    has_home = any(
        word in text
        for word in home_words
    )

    has_affordability = any(
        phrase in text
        for phrase in affordability_words
    )

    if has_home and has_affordability:
        return True

    # --------------------------------------------------------
    # Kannada detailed affordability
    # --------------------------------------------------------

    kannada_income = [
        "ಪ್ರತಿ ತಿಂಗಳು",
        "ತಿಂಗಳಿಗೆ",
        "ಸಂಪಾದಿಸುತ್ತೇನೆ",
        "ಆದಾಯ",
        "ಸಂಬಳ",
        "ಗಳಿಸುತ್ತೇನೆ",
    ]

    kannada_money = [
        "ಲಕ್ಷ",
        "ಲಕ್ಷಗಳು",
        "ರೂಪಾಯಿ",
        "ರೂಪಾಯಿಗಳು",
    ]

    if (
        any(x in text for x in ["ಮನೆ", "ಮನೆಯ"])
        and any(x in text for x in [
            "ಖರೀದಿಸಲು",
            "ಖರೀದಿಸಬೇಕು",
            "ಖರೀದಿಸಬಹುದೇ",
        ])
        and any(x in text for x in kannada_income)
        and any(x in text for x in kannada_money)
    ):
        return True

    # --------------------------------------------------------
    # Hindi detailed affordability
    # --------------------------------------------------------

    hindi_income = [
        "हर महीने",
        "मासिक",
        "कमाता",
        "कमाती",
        "आय",
        "वेतन",
        "कमाई",
    ]

    hindi_money = [
        "लाख",
        "रुपये",
        "रुपए",
    ]

    if (
        any(x in text for x in ["घर", "मकान"])
        and any(x in text for x in [
            "खरीदना",
            "खरीद सकता",
            "खरीद सकती",
        ])
        and any(x in text for x in hindi_income)
        and any(x in text for x in hindi_money)
    ):
        return True

    return False


# ============================================================
# CAR LOAN AFFORDABILITY
# ============================================================

def is_car_loan_affordability(text):
    text = normalize_text(text)

    car_loan_phrases = [
        "car loan",
        "vehicle loan",
        "auto loan",
        "car finance",
        "vehicle finance",
        "loan for car",
        "loan to buy a car",
        "loan to buy car",
    ]

    car_words = [
        "car",
        "vehicle",

        # Hindi
        "गाड़ी",
        "कार",
        "वाहन",

        # Kannada
        "ಕಾರು",
        "ವಾಹನ",

        # Tamil
        "கார்",
        "வாகனம்",

        # Telugu
        "కారు",
        "వాహనం",

        # Malayalam
        "കാർ",
        "വാഹനം",

        # Punjabi
        "ਕਾਰ",
        "ਵਾਹਨ",
    ]

    affordability_words = [
        "can i afford",
        "afford",
        "affordable",
        "afford it",
        "afford this",
        "afford the car",
        "afford a car",
        "eligibility",
        "eligible",
        "emi",
        "can i get",
        "can i buy",
    ]

    has_car_loan = any(
        phrase in text
        for phrase in car_loan_phrases
    )

    has_car = any(
        word in text
        for word in car_words
    )

    has_affordability = any(
        phrase in text
        for phrase in affordability_words
    )

    if has_car and has_affordability:
        return True

    if has_car_loan and (
        has_affordability
        or contains_money(text)
    ):
        return True

    return False


# ============================================================
# PERSONAL LOAN NATURAL LANGUAGE DETECTION
# ============================================================

def is_personal_loan_question(text):
    text = normalize_text(text)

    direct_phrases = [
        "personal loan",
        "personal finance",
        "personal borrowing",
        "loan for personal use",
        "loan for personal expense",
        "loan for personal expenses",

        # Hindi
        "पर्सनल लोन",
        "व्यक्तिगत ऋण",
        "व्यक्तिगत लोन",

        # Kannada
        "ವೈಯಕ್ತಿಕ ಸಾಲ",
        "ಪರ್ಸನಲ್ ಲೋನ್",

        # Tamil
        "தனிநபர் கடன்",
        "தனிப்பட்ட கடன்",

        # Telugu
        "వ్యక్తిగత రుణం",
        "పర్సనల్ లోన్",

        # Malayalam
        "വ്യക്തിഗത വായ്പ",
        "പേഴ്സണൽ ലോൺ",

        # Punjabi
        "ਨਿੱਜੀ ਕਰਜ਼ਾ",
        "ਪਰਸਨਲ ਲੋਨ",
    ]

    if any(
        phrase in text
        for phrase in direct_phrases
    ):
        return True

    borrowing_words = [
        "borrow",
        "borrow money",
        "borrow funds",
        "need to borrow",
        "want to borrow",
        "need money",
        "need funds",
    ]

    personal_words = [
        "personal",
        "personal expense",
        "personal expenses",
        "personal use",
        "wedding",
        "medical",
        "emergency",
        "education",
        "renovation",
        "debt repayment",
    ]

    has_borrowing = any(
        phrase in text
        for phrase in borrowing_words
    )

    has_personal_purpose = any(
        phrase in text
        for phrase in personal_words
    )

    if has_borrowing and has_personal_purpose:
        return True

    if has_borrowing and contains_money(text):
        return True

    # Hindi
    hindi_borrow = [
        "उधार",
        "उधार लेना",
        "पैसे चाहिए",
        "पैसे उधार",
    ]

    hindi_personal = [
        "व्यक्तिगत",
        "निजी",
        "शादी",
        "चिकित्सा",
        "आपातकाल",
        "खर्च",
    ]

    if (
        any(x in text for x in hindi_borrow)
        and any(x in text for x in hindi_personal)
    ):
        return True

    # Kannada
    kannada_borrow = [
        "ಸಾಲವಾಗಿ",
        "ಸಾಲ ಬೇಕು",
        "ಹಣ ಬೇಕು",
        "ಹಣ ಸಾಲವಾಗಿ",
    ]

    kannada_personal = [
        "ವೈಯಕ್ತಿಕ",
        "ಖರ್ಚು",
        "ವೆಚ್ಚ",
        "ಮದುವೆ",
        "ತುರ್ತು",
        "ವೈದ್ಯಕೀಯ",
    ]

    if (
        any(x in text for x in kannada_borrow)
        and any(x in text for x in kannada_personal)
    ):
        return True

    # Tamil
    tamil_borrow = [
        "கடன்",
        "கடன் வாங்க",
        "பணம் வேண்டும்",
        "கடன் பணம்",
    ]

    tamil_personal = [
        "தனிப்பட்ட",
        "தனிநபர்",
        "செலவு",
        "திருமணம்",
        "மருத்துவ",
        "அவசரம்",
    ]

    if (
        any(x in text for x in tamil_borrow)
        and any(x in text for x in tamil_personal)
    ):
        return True

    # Telugu
    telugu_borrow = [
        "అప్పు",
        "అప్పుగా",
        "డబ్బు కావాలి",
        "అప్పుగా డబ్బు",
    ]

    telugu_personal = [
        "వ్యక్తిగత",
        "ఖర్చు",
        "పెళ్లి",
        "వైద్య",
        "అత్యవసర",
    ]

    if (
        any(x in text for x in telugu_borrow)
        and any(x in text for x in telugu_personal)
    ):
        return True

    # Malayalam
    malayalam_borrow = [
        "കടം",
        "കടമായി",
        "പണം വേണം",
        "കടമായി പണം",
    ]

    malayalam_personal = [
        "വ്യക്തിഗത",
        "ചെലവ്",
        "വിവാഹം",
        "മെഡിക്കൽ",
        "അടിയന്തിര",
    ]

    if (
        any(x in text for x in malayalam_borrow)
        and any(x in text for x in malayalam_personal)
    ):
        return True

    # Punjabi
    punjabi_borrow = [
        "ਉਧਾਰ",
        "ਉਧਾਰ ਪੈਸੇ",
        "ਪੈਸੇ ਚਾਹੀਦੇ",
        "ਕਰਜ਼ਾ",
    ]

    punjabi_personal = [
        "ਨਿੱਜੀ",
        "ਖਰਚਾ",
        "ਵਿਆਹ",
        "ਮੈਡੀਕਲ",
        "ਐਮਰਜੈਂਸੀ",
    ]

    if (
        any(x in text for x in punjabi_borrow)
        and any(x in text for x in punjabi_personal)
    ):
        return True

    return False


# ============================================================
# MAIN INTENT DETECTOR
# ============================================================

def detect_intent(text):
    text = normalize_text(text)

    if not text:
        return "unknown"

    # ========================================================
    # 1. CREDIT / DEBIT CARD PRIORITY
    # ========================================================

    if (
        "credit card" in text
        or "credit cards" in text
        or "debit card" in text
        or "debit cards" in text

        # Hindi
        or "क्रेडिट कार्ड" in text
        or "डेबिट कार्ड" in text

        # Kannada
        or "ಕ್ರೆಡಿಟ್ ಕಾರ್ಡ್" in text
        or "ಡೆಬಿಟ್ ಕಾರ್ಡ್" in text

        # Tamil
        or "கிரெடிட் கார்டு" in text
        or "டெபிட் கார்டு" in text

        # Telugu
        or "క్రెడిట్ కార్డు" in text
        or "డెబిట్ కార్డు" in text

        # Malayalam
        or "ക്രെഡിറ്റ് കാർഡ്" in text
        or "ഡെബിറ്റ് കാർഡ്" in text

        # Punjabi
        or "ਕ੍ਰੈਡਿਟ ਕਾਰਡ" in text
        or "ਡੈਬਿਟ ਕਾਰਡ" in text
    ):
        return "cards"

    # ========================================================
    # 2. CAR LOAN AFFORDABILITY
    # IMPORTANT: CAR MUST COME BEFORE HOME
    # ========================================================

    if is_car_loan_affordability(text):
        return "car_loan"

    # ========================================================
    # 3. HOME LOAN AFFORDABILITY
    # ========================================================

    if is_home_loan_affordability(text):
        return "home_loan_affordability"

    # ========================================================
    # 4. PERSONAL LOAN
    # ========================================================

    if is_personal_loan_question(text):
        return "personal_loan"

    # ========================================================
    # 5. NORMAL INTENT SCORING
    # ========================================================

    scores = {}

    for intent, keywords in INTENT_KEYWORDS.items():

        score = 0

        for keyword in keywords:

            keyword = normalize_text(keyword)

            if not keyword:
                continue

            if keyword in text:

                # Longer phrases get higher score
                words = len(keyword.split())

                score += words

        if score > 0:
            scores[intent] = score

    # ========================================================
    # 6. SPECIAL PRIORITY
    # ========================================================

    if "sip" in scores:
        return "sip"

    if "fd" in scores:
        return "fd"

    if "rd" in scores:
        return "rd"

    if "car_loan" in scores:
        return "car_loan"

    if "home_loan" in scores:
        return "home_loan"

    if "cards" in scores:
        return "cards"

    if "kyc" in scores:
        return "kyc"

    if "upi" in scores:
        return "upi"

    if "insurance" in scores:
        return "insurance"

    if "account_opening" in scores:
        return "account_opening"

    if "account_closing" in scores:
        return "account_closing"

    if "investment" in scores:
        return "investment"

    # ========================================================
    # 7. BEST INTENT
    # ========================================================

    if scores:
        return max(
            scores,
            key=scores.get
        )

    # ========================================================
    # 8. UNKNOWN
    # ========================================================

    return "unknown"