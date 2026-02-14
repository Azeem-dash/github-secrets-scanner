import re
from typing import Dict, List, Any

class PatternMatcher:
    def __init__(self):
        # High Precision Secret Patterns
        self.secret_patterns = {
            "OpenAI API Key": [
                r"sk-[a-zA-Z0-9]{20,}",
                r"sk-proj-[a-zA-Z0-9]{20,}",
                r"sk-[a-zA-Z0-9]{48}",
            ],
            "GitHub Token": [
                r"ghp_[a-zA-Z0-9]{36}",
                r"gho_[a-zA-Z0-9]{36}",
                r"ghu_[a-zA-Z0-9]{36}",
                r"ghs_[a-zA-Z0-9]{36}",
                r"ghr_[a-zA-Z0-9]{36}",
            ],
            "AWS Access Key": [
                r"AKIA[0-9A-Z]{16}",
                r"aws_access_key_id\s*=\s*['\"]?[A-Z0-9]{20}['\"]?",
            ],
            "AWS Secret Key": [
                r"aws_secret_access_key\s*=\s*['\"]?[0-9a-zA-Z/+]{40}['\"]?",
            ],
            "Stripe Secret Key": [
                r"sk_live_[0-9a-zA-Z]{24}",
                r"sk_test_[0-9a-zA-Z]{24}",
            ],
            "Slack Webhook": [
                r"https://hooks\.slack\.com/services/T[a-zA-Z0-9_]+/B[a-zA-Z0-9_]+/[a-zA-Z0-9_]+",
            ],
            "Google Cloud API Key": [
                r"AIza[0-9A-Za-z-_]{35}",
            ],
            "Database URL": [
                r"mongodb(\+srv)?://[^\s]+",
                r"postgresql://[^\s]+",
                r"mysql://[^\s]+",
                r"redis://[^\s]+",
            ],
            "Private Key": [
                r"-----BEGIN PRIVATE KEY-----",
                r"-----BEGIN RSA PRIVATE KEY-----",
            ],
        }

    def scan_text(self, text: str) -> List[Dict[str, str]]:
        """Scan a block of text for multiple secret patterns."""
        findings = []
        for secret_type, patterns in self.secret_patterns.items():
            for pattern in patterns:
                matches = re.finditer(pattern, text, re.IGNORECASE)
                for match in matches:
                    findings.append({
                        "type": secret_type,
                        "match": match.group(),
                        "start": match.start(),
                        "end": match.end(),
                        "severity": self._get_severity(secret_type)
                    })
        return findings

    def _get_severity(self, secret_type: str) -> str:
        high_severity = [
            "OpenAI API Key", "GitHub Token", "AWS Access Key", 
            "AWS Secret Key", "Stripe Secret Key", "Private Key"
        ]
        if secret_type in high_severity:
            return "high"
        return "medium"
