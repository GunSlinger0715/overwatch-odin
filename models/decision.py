# =========================================================
# Odin Decision Model
#
# Purpose:
# Represent a standardized operational
# decision produced by Odin.
#
# Philosophy:
# Wisdom Before Action.
# =========================================================

class Decision:

    def __init__(
        self,
        decision,
        recommended_action, 
        reason, 
        confidence 
    ):

        self.decision = decision

        self.recommended_action = (
            recommended_action
        )

        self.reason = reason

        self.confidence = confidence
    
    def __str__(self):

        return (
            f"Decision("
            f"decision='{self.decision}', "
            f"recommended_action='{self.recommended_action}',"
            f"reason='{self.reason}', "
            f"confidence={self.confidence}"
            f")"
        )