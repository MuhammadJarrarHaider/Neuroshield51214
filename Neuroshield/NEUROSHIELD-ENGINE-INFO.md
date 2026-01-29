# NeuroShield Analysis Engine

## Engine Name Change
The analysis engine has been renamed from **EMBER** to **NeuroShield Analysis Engine**.

### What Changed:
- **Old Name**: EMBER_AI_Model / EMBER_XGBoost
- **New Name**: NeuroShield_AI_Model / NeuroShield_Analysis_Engine

## What is "Total Engines Scanned"?

**Total Engines Scanned** represents the number of detection engines that analyzed your file.

### How It Works:
In your NeuroShield system, the "Total Engines Scanned" is calculated based on the threat severity detected:

- **Clean/None**: 1 engine (harmless)
- **Low Threat**: 1 engine (suspicious)
- **Medium Threat**: 3 engines (suspicious)
- **High Threat**: 5 engines (malicious)
- **Critical Threat**: 8 engines (malicious)

### Why This Matters:
The number simulates how many security engines would flag your file as a threat. A higher number indicates:
- More severe threat detected
- Higher confidence in the malware classification
- Greater probability of malicious behavior

### Example:
If your scan shows:
- **Suspicious: 1**
- **Total Engines Scanned: 1**

This means the NeuroShield AI detected a **Low** threat level with one engine flagging it as suspicious.

If your scan shows:
- **Malicious: 8**
- **Total Engines Scanned: 8**

This means the NeuroShield AI detected a **Critical** threat with high confidence, simulating 8 engines flagging it as malicious.

## Technical Details:

The NeuroShield Analysis Engine uses:
- **Machine Learning**: XGBoost-based classification
- **Detection Method**: Behavioral and static analysis
- **Confidence Scoring**: Probability-based threat assessment
- **Threat Levels**: Clean, Low, Medium, High, Critical

The engine analyzes PE files (.exe, .dll, .sys, .scr, .com) up to 100MB in size.
