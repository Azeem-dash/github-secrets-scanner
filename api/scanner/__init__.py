from .diff_parser import DiffParser
from .pattern_matcher import PatternMatcher
from .remediation import RemediationEngine

class SecretScanner:
    def __init__(self, guides_path=None):
        self.parser = DiffParser()
        self.matcher = PatternMatcher()
        self.remediation = RemediationEngine(guides_path)

    def scan_diff(self, diff_text: str):
        """
        High-level method to scan a git diff and return a remediation comment if needed.
        """
        added_lines = self.parser.get_added_lines(diff_text)
        all_findings = []
        
        for line in added_lines:
            findings = self.matcher.scan_text(line['content'])
            if findings:
                # Add file context to findings
                for f in findings:
                    f['file'] = line['file']
                all_findings.extend(findings)
                
        if not all_findings:
            return None
            
        comment = self.remediation.generate_comment(all_findings)
        return comment
