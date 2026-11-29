from django.http import JsonResponse
from django.shortcuts import render

from banking.intelligence.ai_engine import process_question


# ============================================================
# HOME PAGE
# ============================================================

def home(request):
    return render(
        request,
        "home.html"
    )


# ============================================================
# ASK BANKING AI
# ============================================================

def ask_banking(request):

    question = request.GET.get(
        "question",
        ""
    ).strip()

    if not question:
        return JsonResponse({
            "success": False,
            "error": "Please enter a question."
        })

    try:

        # Process the user's question
        result = process_question(question)

        # ----------------------------------------------------
        # Get decision safely
        # ----------------------------------------------------

        decision = result.get(
            "decision",
            {}
        )

        if not isinstance(decision, dict):
            decision = {}

        # ----------------------------------------------------
        # Get calculation safely
        # ----------------------------------------------------

        calculation = decision.get(
            "calculation",
            None
        )

        # ----------------------------------------------------
        # Return response
        # ----------------------------------------------------

        return JsonResponse({
            "success": True,

            "question": result.get(
                "question",
                question
            ),

            "original_question": result.get(
                "original_question",
                question
            ),

            "language": result.get(
                "language",
                "english"
            ),

            "language_code": result.get(
                "language_code",
                "en"
            ),

            "intent": result.get(
                "intent",
                "unknown"
            ),

            "extracted": result.get(
                "extracted",
                {}
            ),

            "decision": decision,

            "calculation": calculation,

            "answer": result.get(
                "answer",
                "I could not generate an answer."
            ),
        })

    except Exception as e:

        print("===================================")
        print("BANKING ERROR")
        print("===================================")
        print(type(e).__name__)
        print(str(e))
        print("===================================")

        return JsonResponse({
            "success": False,
            "error": str(e)
        })