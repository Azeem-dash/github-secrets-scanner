#!/usr/bin/env python3
"""
Demo script showing how to use GitHub Secrets Scanner with a token
This demonstrates the full capabilities when authenticated
"""

import os

from github_secrets_scanner import GitHubSecretsScanner


def main():
    print("🔐 GitHub Secrets Scanner - Token Demo")
    print("======================================")
    print()

    # Check if token is provided via environment variable
    github_token = os.getenv("GITHUB_TOKEN")

    if not github_token:
        print("❌ No GitHub token found!")
        print()
        print("To run this demo, set your GitHub token as an environment variable:")
        print("  export GITHUB_TOKEN='your_token_here'")
        print("  python3 demo_with_token.py")
        print()
        print("Or run the main script directly:")
        print("  python3 github_secrets_scanner.py --token YOUR_TOKEN")
        print()
        print("Get a token at: https://github.com/settings/tokens")
        return

    print("✅ GitHub token found in environment")
    print(f"Token: {github_token[:8]}...{github_token[-4:]}")
    print()

    # Initialize scanner with token
    scanner = GitHubSecretsScanner(github_token)

    # Define search terms for demonstration
    search_terms = [
        "sk-proj",  # OpenAI project API keys
        "OPENAI_API_KEY",  # OpenAI environment variables
        ".env",  # Environment files
        "api_key",  # Generic API keys
        "secret_key",  # Secret keys
    ]

    print("🔍 Starting authenticated scan...")
    print(f"Search terms: {', '.join(search_terms)}")
    print("With token, you get 5,000 requests/hour vs 60 without")
    print()

    # Perform scan with limited pages for demo
    results = scanner.scan_for_secrets(search_terms, max_pages=2)

    print(f"\n✅ Scan completed! Found {len(results)} potential issues.")

    if results:
        # Generate detailed report
        report = scanner.generate_report(results, "demo_report.md")

        # Export to JSON
        scanner.export_to_json(results, "demo_results.json")

        # Show summary
        high_severity = [r for r in results if r["severity"] == "high"]
        medium_severity = [r for r in results if r["severity"] == "medium"]

        print(f"\n📊 Results Summary:")
        print(f"- High Severity: {len(high_severity)}")
        print(f"- Medium Severity: {len(medium_severity)}")

        # Show some examples
        if high_severity:
            print(f"\n🚨 High Severity Examples:")
            for result in high_severity[:3]:
                repo = result["repository"]
                issues = [issue["type"] for issue in result["potential_issues"]]
                print(f"  • {repo['full_name']}: {', '.join(issues)}")

        if medium_severity:
            print(f"\n⚠️  Medium Severity Examples:")
            for result in medium_severity[:3]:
                repo = result["repository"]
                issues = [issue["type"] for issue in result["potential_issues"]]
                print(f"  • {repo['full_name']}: {', '.join(issues)}")

        print(f"\n📁 Reports generated:")
        print(f"  • Markdown: demo_report.md")
        print(f"  • JSON: demo_results.json")

        print(f"\n🎯 Next Steps:")
        print("1. Review the generated reports")
        print("2. Contact repository owners about security issues")
        print("3. Consider opening GitHub issues for public repos")
        print("4. Share security best practices")

    else:
        print("No potential security issues found in this scan.")
        print("This could mean:")
        print("- The search terms didn't match any public repositories")
        print("- Repositories have been cleaned up")
        print("- The scan was limited by page count")


if __name__ == "__main__":
    main()
