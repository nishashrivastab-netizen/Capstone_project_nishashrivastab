
import os
import json
from google import genai
from google.genai import types


def generate_scr_narrative_offline(findings: dict) -> dict:
    """Generate a deterministic SCR narrative without API or internet."""

    payment_rates = findings["return_rate_by_payment"]
    risk = findings["highest_risk_segment"]
    peak = findings["true_peak_month"]
    outlier = findings["outlier_inflated_month"]

    narrative = f"""
Situation

Mamaearth's cleaned total revenue is INR {findings["cleaned_total_revenue_inr"]:,.2f}.
The COD return rate is {payment_rates["COD"]}%,
while CARD is {payment_rates["CARD"]}% and UPI is {payment_rates["UPI"]}%.

Complication

The duplicate-driven reconciliation delta is INR {findings["duplicate_reconciliation_delta_inr"]:,.2f}.
The highest-risk segment is {risk["payment_method"]} in Tier-{risk["city_tier"]} cities,
with a return rate of {risk["return_rate_pct"]}%.
January's apparent revenue was INR {outlier["apparent_revenue_inr"]:,.2f},
but its corrected revenue was INR {outlier["corrected_revenue_inr"]:,.2f}
after accounting for the outlier orders.

Resolution

The true peak month is March ({peak["month"]}),
with revenue of INR {peak["revenue_inr"]:,.2f}.
Mamaearth should prioritize COD returns in Tier-2 cities,
monitor duplicate reconciliation, and use corrected monthly revenue for business planning.
"""

    return {
        "status": "success",
        "narrative": narrative,
        "tokens": 0
    }


def generate_scr_narrative(findings: dict) -> dict:

    system_instruction = """
    You are a senior data analyst writing for Mamaearth's regional ops and finance heads.

    Write the report using exactly three labeled sections:
    Situation, Complication, Resolution.

    Every number in the output must come from the supplied findings
    and must appear with the same value. Do not invent statistics.
    """

    contents = f"""
    Prepare a business narrative using these verified findings:

    {json.dumps(findings, indent=4)}

    Explain the business situation, the main complication,
    and the recommended resolution using the SCR structure.
    """

    try:
        api_key = os.getenv("NS_API_KEY")

        if not api_key:
            try:
                from google.colab import userdata
                api_key = userdata.get("NS_API_KEY")
            except Exception:
                api_key = None

        if not api_key:
            raise ValueError("Gemini API key not found.")

        client = genai.Client(
            api_key=api_key,
            http_options=types.HttpOptions(timeout=30000)
        )

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=contents,
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
                temperature=0.0,
                max_output_tokens=500
            )
        )

        usage = getattr(response, "usage_metadata", None)

        return {
            "status": "success",
            "narrative": response.text,
            "tokens": getattr(usage, "total_token_count", 0)
        }

    except Exception as err:
        return {
            "status": "error",
            "narrative": None,
            "message": str(err)
        }


def generate_narrative_with_fallback(findings: dict) -> dict:
    """Use offline narrative whenever the online call fails."""

    result = generate_scr_narrative(findings)

    if result["status"] == "error":
        print("Gemini unavailable. Using offline fallback.")
        return generate_scr_narrative_offline(findings)

    return result


if __name__ == "__main__":

    findings_path = os.path.join(
        os.path.dirname(__file__),
        "findings.json"
    )

    with open(findings_path, "r", encoding="utf-8") as file:
        findings = json.load(file)

    result = generate_narrative_with_fallback(findings)

    if result["status"] == "success":
        print("\nNarrative generated successfully:\n")
        print(result["narrative"])
        print("\nTokens used:", result.get("tokens", 0))
    else:
        print("Narrative generation failed:")
        print(result.get("message", "Unknown error"))
