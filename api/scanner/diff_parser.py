from typing import List, Dict, Any

class DiffParser:
    @staticmethod
    def get_added_lines(diff_text: str) -> List[Dict[str, Any]]:
        """
        Parses a git diff and returns a list of dictionaries containing
        metadata about each added line.
        """
        added_lines = []
        current_file = None
        
        for line in diff_text.splitlines():
            # Extract filename from diff header
            if line.startswith('+++ b/'):
                current_file = line[6:]
                continue
            
            # Identify added lines (start with '+' but not '+++')
            if line.startswith('+') and not line.startswith('+++'):
                content = line[1:]  # Remove the '+' prefix
                if content.strip():  # Skip empty added lines
                    added_lines.append({
                        "file": current_file,
                        "content": content
                    })
                    
        return added_lines
