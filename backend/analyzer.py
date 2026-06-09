def analyze_fault(temperature, vibration):
    """
    Predictive Maintenance Fault Analyzer
    """

    # ---------------------------------
    # Critical Risk
    # ---------------------------------
    if temperature > 90 and vibration > 8:

        return {
            "risk": "Critical",
            "status": "Offline - Immediate Attention Required",
            "fault": "Bearing Overheating & Severe Imbalance",
            "root_cause": [
                "Severe lack of lubrication",
                "Critical mechanical misalignment",
                "Bearing degradation",
                "Cooling system malfunction"
            ],
            "rul": "0-2 Hours",
            "urgency": "Immediate intervention required",
            "immediate_actions": [
                "Stop equipment immediately",
                "Initiate emergency cooling protocol",
                "Inspect bearings",
                "Check lubrication system"
            ],
            "recommendations": [
                "Replace main bearings",
                "Perform full laser alignment on shaft",
                "Inspect housing for heat damage",
                "Install predictive vibration monitoring"
            ]
        }

    # ---------------------------------
    # High Risk
    # ---------------------------------
    elif temperature > 90:

        return {
            "risk": "High",
            "status": "High Risk - Immediate Inspection Required",
            "fault": "Motor Overheating",
            "root_cause": [
                "Cooling system degradation",
                "Blocked ventilation",
                "Excessive mechanical load",
                "Lubrication deficiency"
            ],
            "rul": "24-48 Hours",
            "urgency": "Inspection required within next shift",
            "immediate_actions": [
                "Inspect cooling fans",
                "Reduce equipment load",
                "Check lubricant levels"
            ],
            "recommendations": [
                "Inspect motor windings",
                "Clean cooling ducts",
                "Service cooling system",
                "Schedule maintenance inspection"
            ]
        }

    # ---------------------------------
    # Medium Risk
    # ---------------------------------
    elif temperature > 75 or vibration > 5:

        return {
            "risk": "Medium",
            "status": "Warning - Operating Near Upper Limits",
            "fault": "Early Stage Bearing Wear",
            "root_cause": [
                "Contamination in lubricant",
                "Slight load imbalance",
                "Minor shaft misalignment"
            ],
            "rul": "48-72 Hours",
            "urgency": "Schedule maintenance within 2 shifts",
            "immediate_actions": [
                "Increase monitoring frequency",
                "Verify auto-lubrication system",
                "Inspect vibration trends"
            ],
            "recommendations": [
                "Schedule inspection during next downtime",
                "Flush and replace lubricating oil",
                "Perform vibration analysis"
            ]
        }

    # ---------------------------------
    # Low Risk
    # ---------------------------------
    else:

        return {
            "risk": "Low",
            "status": "Operating Normally",
            "fault": "None Detected",
            "root_cause": [
                "System operating within normal limits"
            ],
            "rul": "1000+ Hours",
            "urgency": "Routine",
            "immediate_actions": [
                "Continue normal operation"
            ],
            "recommendations": [
                "Follow preventive maintenance schedule",
                "Continue periodic inspections"
            ]
        }