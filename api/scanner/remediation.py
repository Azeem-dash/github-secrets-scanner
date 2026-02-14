import json
import os
from typing import List, Dict, Any

class RemediationEngine:
    def __init__(self, guides_path: str = None):
        if guides_path is None:
            # Default path relative to this file
            base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            guides_path = os.path.join(base_dir, 'data', 'remediation_guides.json')
            
        with open(guides_path, 'r') as f:
            self.guides = json.load(f)

    def generate_comment(self, findings: List[Dict[str, Any]]) -> str:
        """Generates a markdown comment for a GitHub PR based on findings."""
        if not findings:
            return ""

        comment = "## ⚠️ Security Guard Alert: Secrets Detected\n\n"
        comment += "Our automated scan detected potential sensitive information in your changes. **Please address these immediately to prevent security breaches.**\n\n"
        
        # Group by type for cleaner output
        grouped_findings = {}
        for f in findings:
            t = f['type']
            if t not in grouped_findings:
                grouped_findings[t] = []
            grouped_findings[t].append(f)

        for secret_type, instances in grouped_findings.items():
            severity = instances[0].get('severity', 'medium').upper()
            icon = "🚨" if severity == "HIGH" else "⚠️"
            
            comment += f"### {icon} {secret_type} (Severity: {severity})\n"
            comment += f"- Found in {len(instances)} location(s).\n"
            
            guide = self.guides.get(secret_type, {})
            if guide:
                comment += "\n**How to fix:**\n"
                for i, step in enumerate(guide.get('steps', []), 1):
                    comment += f"{i}. {step}\n"
            
            comment += "\n---\n"

        comment += "\n*Note: If this is a false positive, please notify your security lead. Use environment variables for all secrets.*"
        
        return comment
