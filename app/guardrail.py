from llm_guard.input_scanners import PromptInjection, Anonymize, Toxicity
from llm_guard.vault import Vault

vault = Vault()

_scanners = [
    PromptInjection(),
    Anonymize(vault=vault),
    Toxicity(),
]

def scan_prompt(prompt: str) -> dict:
    """
    Runs the prompt through all guardrail scanners.
    Returns a dict with the overall verdict, per-scanner results, and the sanitized text.
    """
    sanitized = prompt
    scanner_results = []
    overall_valid = True

    for scanner in _scanners:
        sanitized, is_valid, risk_score = scanner.scan(sanitized)
        scanner_results.append({
            "scanner": scanner.__class__.__name__,
            "valid": is_valid,
            "risk_score": risk_score,
        })
        if not is_valid:
            overall_valid = False

    return {
        "allowed": overall_valid,
        "sanitized_text": sanitized,
        "scanner_results": scanner_results,
    }