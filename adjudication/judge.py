# =========================================================
# Odin Judgement Engine
#
# Purpose:
# Convert intelligence classifications
# into operational decisions.
#
# Philosophy:
# Wisdom Before Action.
# =========================================================

from models.decision import Decision


def judge_finding(classification):

    if classification == "MALICIOUS":

        return Decision(
            decision="ESCALATE",
            recommended_action="ROUTE_TO_THOR", 
            reason="Malicious indicators detected",
            confidence=0.97
        )

    if classification == "MISCONFIGURATION":

        return Decision(
            decision="CORRECTABLE",
            recommended_action="ROUTE_TO_FORGE", 
            reason="Recoverable endpoint misconfiguration",
            confidence=0.91

        )

    return Decision(
        decision="HOLD",
        recommended_action="ROUTE_TO_BLACK_CELLS", 
        reason="Classification requires further analysis",
        confidence=0.50
    )