# =========================================================
# Odin Adjudication Engine
#
# Purpose:
# Evaluate findings and determine
# appropriate operational decisions.
#
# Philosophy:
# Wisdom Before Action.
# =========================================================


def judge_finding(classification):
    """
    Determine operational decision.
    """

    if classification == "MISCONFIGURATION":
        return {
            "decision": "CORRECTABLE",
            "recommended_action":
                "ROUTE_TO_FORGE"
        }

    if classification == "MALICIOUS":
        return {
            "decision": "ESCALATE",
            "recommended_action":
                "ROUTE_TO_THOR"
        }

    return {
        "decision": "HOLD",
        "recommended_action":
            "ROUTE_TO_BLACK_CELLS"
    }