# EMBER Model Threshold Configuration

## Malware Detection Threshold

**Threshold:** 7% (0.07)

If malware probability is **≥ 7%**, the file is classified as **Malicious**.
If malware probability is **< 7%**, the file is classified as **Benign**.

## Threat Severity Levels

When a file is detected as malicious (≥ 7%), the severity is categorized as:

| Severity | Probability Range | Description |
|----------|------------------|-------------|
| **Critical** | > 50% | Extremely dangerous, immediate action required |
| **High** | > 35% and ≤ 50% | High risk, should be quarantined |
| **Medium** | > 20% and ≤ 35% | Moderate risk, investigate further |
| **Low** | ≥ 7% and ≤ 20% | Low risk but suspicious, monitor |
| **None** | < 7% | Clean/Benign file |

## Examples

### Example 1: Critical Threat
```
Malware Probability: 85%
Verdict: Malicious
Threat Severity: Critical
```

### Example 2: High Threat
```
Malware Probability: 42%
Verdict: Malicious
Threat Severity: High
```

### Example 3: Medium Threat
```
Malware Probability: 28%
Verdict: Malicious
Threat Severity: Medium
```

### Example 4: Low Threat
```
Malware Probability: 15%
Verdict: Malicious
Threat Severity: Low
```

### Example 5: Benign
```
Malware Probability: 3%
Verdict: Benign
Threat Severity: None
```

## UI Mapping

The threat severity is mapped to detection statistics for the UI:

| Severity | Malicious Count | Suspicious Count | Harmless Count |
|----------|----------------|------------------|----------------|
| Critical | 8 | 0 | 0 |
| High | 5 | 0 | 0 |
| Medium | 0 | 3 | 0 |
| Low | 0 | 1 | 0 |
| None | 0 | 0 | 1 |

This provides a visual representation similar to multiple antivirus engines detecting the threat.

## Color Coding

The UI uses color coding for threat levels:

- **Critical**: Red (#FF0000)
- **High**: Orange Red (#FF4500)
- **Medium**: Orange (#FFA500)
- **Low**: Yellow (#FFFF00)
- **Clean**: Green (#008000)

## Implementation Files

### Python (Backend)
**File:** `malware_scanner.py`

```python
MALWARE_THRESHOLD = 0.07  # 7%

if is_malware:
    if malware_prob > 0.50:
        result["threat_severity"] = "Critical"
    elif malware_prob > 0.35:
        result["threat_severity"] = "High"
    elif malware_prob > 0.20:
        result["threat_severity"] = "Medium"
    else:  # >= 7% and <= 20%
        result["threat_severity"] = "Low"
else:
    result["threat_severity"] = "None"
```

### TypeScript (Frontend)
**File:** `Neuroshield/src/ai/flows/scan-file-flow.ts`

Maps severity to UI statistics for display.

## Testing

### Test with Different Thresholds

You can test files with various malware probabilities:

```bash
# Benign file (should be < 7%)
py test_api_speed.py C:\Windows\System32\notepad.exe

# Malicious file (should be > 7%)
py test_api_speed.py <path_to_malware_sample>
```

## Rationale

The 7% threshold is chosen to:
1. **Reduce false negatives** - Catch more potential threats
2. **Balance sensitivity** - Not too aggressive to cause many false positives
3. **Industry standard** - Aligns with common security practices
4. **User safety** - Better to be cautious with potential threats

## Adjusting the Threshold

If you need to change the threshold in the future:

1. **Edit `malware_scanner.py`:**
   ```python
   MALWARE_THRESHOLD = 0.XX  # Change to desired percentage
   ```

2. **Update severity ranges if needed:**
   ```python
   if malware_prob > 0.XX:  # Adjust ranges
       result["threat_severity"] = "Critical"
   ```

3. **Restart Python API:**
   ```bash
   py web_scanner.py
   ```

4. **Test with sample files**

## Notes

- Lower threshold = More sensitive (catches more threats, but may increase false positives)
- Higher threshold = Less sensitive (fewer false positives, but may miss some threats)
- Current 7% threshold is a good balance for most use cases
- Severity levels help users understand the urgency of the threat

## Version History

- **v1.0** - Initial threshold: 50% (too high, missed many threats)
- **v1.1** - Updated threshold: 12% (better, but still conservative)
- **v1.2** - Current threshold: 7% (optimal balance)

## Related Documentation

- `malware_scanner.py` - Core scanner implementation
- `IMPLEMENTATION_SUMMARY.md` - Complete system overview
- `FILE_SCAN_FLOW_COMPLETE.md` - Detailed flow documentation
