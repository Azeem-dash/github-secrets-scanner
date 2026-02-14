from api.scanner import SecretScanner
import os

def test_day1_refactor():
    print("🧪 Testing Day 1 Refactored Scanner...")
    
    # Simulate a git diff containing an OpenAI key
    mock_diff = """diff --git a/src/config.py b/src/config.py
index e69de29..7d8d492 100644
--- a/src/config.py
+++ b/src/config.py
@@ -0,0 +1,2 @@
+import os
+OPENAI_API_KEY = "sk-proj-12345ABCDE67890FGHIJ12345ABCDE67890FGHIJ"
"""

    scanner = SecretScanner()
    comment = scanner.scan_diff(mock_diff)
    
    if comment:
        print("\n✅ Scanner correctly detected the secret!")
        print("\nGenerated Comment Preview:")
        print("-" * 30)
        print(comment[:500] + "...")
        print("-" * 30)
        
        # Basic assertions
        assert "OpenAI API Key" in comment
        assert "Severity: HIGH" in comment
        assert "How to fix:" in comment
        print("\n✨ All Day 1 logic tests passed!")
    else:
        print("\n❌ Scanner failed to detect the secret.")
        exit(1)

if __name__ == "__main__":
    test_day1_refactor()
