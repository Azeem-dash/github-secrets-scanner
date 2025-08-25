#!/usr/bin/env python3
"""
Example usage of the GitHub Secrets Scanner
This script demonstrates how to use the scanner programmatically
"""

from github_secrets_scanner import GitHubSecretsScanner
import json

def main():
    # Initialize the scanner (you can provide a GitHub token for higher rate limits)
    # scanner = GitHubSecretsScanner("your_github_token_here")
    scanner = GitHubSecretsScanner()  # Without token (limited to 60 requests/hour)
    
    # Define custom search terms
    search_terms = [
        "sk-proj",           # OpenAI project API keys
        "OPENAI_API_KEY",    # OpenAI environment variables
        ".env",              # Environment files
        "api_key",           # Generic API keys
        "secret_key",        # Secret keys
        "password",          # Passwords
        "token"              # Generic tokens
    ]
    
    print("🔍 Starting GitHub Secrets Scan...")
    print(f"Search terms: {', '.join(search_terms)}")
    print("Note: Without a GitHub token, you're limited to 60 requests/hour")
    print()
    
    # Perform the scan
    results = scanner.scan_for_secrets(search_terms, max_pages=3)
    
    print(f"\n✅ Scan completed! Found {len(results)} potential issues.")
    
    if results:
        # Generate a report
        report = scanner.generate_report(results, "example_report.md")
        
        # Export to JSON for further processing
        scanner.export_to_json(results, "example_results.json")
        
        # Print summary
        high_severity = [r for r in results if r["severity"] == "high"]
        medium_severity = [r for r in results if r["severity"] == "medium"]
        
        print(f"\n📊 Summary:")
        print(f"- High Severity: {len(high_severity)}")
        print(f"- Medium Severity: {len(medium_severity)}")
        
        # Show some examples
        if high_severity:
            print(f"\n🚨 High Severity Examples:")
            for result in high_severity[:3]:  # Show first 3
                repo = result["repository"]
                issues = [issue["type"] for issue in result["potential_issues"]]
                print(f"  • {repo['full_name']}: {', '.join(issues)}")
        
        if medium_severity:
            print(f"\n⚠️  Medium Severity Examples:")
            for result in medium_severity[:3]:  # Show first 3
                repo = result["repository"]
                issues = [issue["type"] for issue in result["potential_issues"]]
                print(f"  • {repo['full_name']}: {', '.join(issues)}")
        
        print(f"\n📁 Reports generated:")
        print(f"  • Markdown: example_report.md")
        print(f"  • JSON: example_results.json")
        
    else:
        print("No potential security issues found in this scan.")

if __name__ == "__main__":
    main()
