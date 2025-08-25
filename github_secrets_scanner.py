#!/usr/bin/env python3
"""
GitHub Secrets Scanner
A tool to help identify repositories that might contain sensitive information
like API keys, environment variables, or other secrets in public repositories.

This script uses the GitHub Search API to find potential security issues
and provides repository information for notification purposes.
"""

import argparse
import json
import os
import re
import sys
import time
from datetime import datetime
from typing import Any, Dict, List
from urllib.parse import quote_plus

import requests


class GitHubSecretsScanner:
    def __init__(self, github_token: str | None = None):
        """
        Initialize the GitHub Secrets Scanner.

        Args:
            github_token (str): GitHub personal access token for API access
        """
        self.github_token = github_token
        self.base_url = "https://api.github.com"
        self.headers = {
            "Accept": "application/vnd.github.v3.text-match+json",
            "User-Agent": "GitHub-Secrets-Scanner/1.0",
        }

        if github_token:
            self.headers["Authorization"] = f"token {github_token}"

        # Common patterns for secrets and sensitive information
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
                r"[0-9a-zA-Z/+]{40}",
                r"aws_secret_access_key\s*=\s*['\"]?[0-9a-zA-Z/+]{40}['\"]?",
            ],
            "Environment Variables": [
                r"\.env",
                r"environment\s*=",
                r"env\s*=",
                r"process\.env\.",
                r"os\.environ\[",
            ],
            "Database URLs": [
                r"mongodb://[^\s]+",
                r"postgresql://[^\s]+",
                r"mysql://[^\s]+",
                r"redis://[^\s]+",
            ],
            "Private Keys": [
                r"-----BEGIN PRIVATE KEY-----",
                r"-----BEGIN RSA PRIVATE KEY-----",
                r"-----BEGIN DSA PRIVATE KEY-----",
                r"-----BEGIN EC PRIVATE KEY-----",
            ],
            "JWT Tokens": [r"eyJ[A-Za-z0-9-_=]+\.[A-Za-z0-9-_=]+\.?[A-Za-z0-9-_.+/=]*"],
        }

        # Search queries for different types of secrets
        self.search_queries = {
            "OpenAI API Keys": ["sk-proj", "sk-", "openai api key", "OPENAI_API_KEY"],
            "Environment Files": [".env", "environment", "config"],
            "API Keys": ["api_key", "api_secret", "access_token", "secret_key"],
            "Database Credentials": [
                "database_url",
                "db_password",
                "mongodb://",
                "postgresql://",
            ],
        }

    def search_github(
        self, query: str, search_type: str = "code", page: int = 1
    ) -> Dict[str, Any]:
        """
        Search GitHub using the Search API.

        Args:
            query (str): Search query
            search_type (str): Type of search (code, repositories, etc.)
            page (int): Page number for pagination

        Returns:
            Dict containing search results
        """
        url = f"{self.base_url}/search/{search_type}"
        params = {"q": query, "page": page, "per_page": 100, "sort": "indexed"}

        try:
            response = requests.get(url, headers=self.headers, params=params)

            # Handle different HTTP status codes
            if response.status_code == 401:
                if not self.github_token:
                    print(f"❌ Authentication required for GitHub Search API.")
                    print(f"   Please provide a GitHub token using --token option")
                    print(f"   Get a token at: https://github.com/settings/tokens")
                    return {
                        "items": [],
                        "total_count": 0,
                        "error": "authentication_required",
                    }
                else:
                    print(f"❌ Invalid GitHub token provided")
                    return {"items": [], "total_count": 0, "error": "invalid_token"}

            elif response.status_code == 403:
                print(f"❌ Rate limit exceeded or access forbidden")
                return {"items": [], "total_count": 0, "error": "rate_limit"}

            elif response.status_code == 422:
                print(f"❌ Invalid search query: {query}")
                return {"items": [], "total_count": 0, "error": "invalid_query"}

            response.raise_for_status()

            # Check rate limiting
            if "X-RateLimit-Remaining" in response.headers:
                remaining = int(response.headers["X-RateLimit-Remaining"])
                if remaining == 0:
                    reset_time = int(response.headers["X-RateLimit-Reset"])
                    wait_time = reset_time - int(time.time())
                    if wait_time > 0:
                        print(f"Rate limit exceeded. Waiting {wait_time} seconds...")
                        time.sleep(wait_time)
                        return self.search_github(query, search_type, page)

            return response.json()

        except requests.exceptions.RequestException as e:
            print(f"Error searching GitHub: {e}")
            return {"items": [], "total_count": 0, "error": "request_error"}

    def analyze_repository(self, repo_full_name: str) -> Dict[str, Any]:
        """
        Get detailed information about a repository.

        Args:
            repo_full_name (str): Repository full name (owner/repo)

        Returns:
            Dict containing repository information
        """
        url = f"{self.base_url}/repos/{repo_full_name}"

        try:
            response = requests.get(url, headers=self.headers)

            if response.status_code == 401:
                print(f"❌ Authentication required for repository access")
                return {}
            elif response.status_code == 404:
                print(f"❌ Repository not found: {repo_full_name}")
                return {}

            response.raise_for_status()
            return response.json()

        except requests.exceptions.RequestException as e:
            print(f"Error getting repository info for {repo_full_name}: {e}")
            return {}

    def scan_for_secrets(
        self, search_terms: List[str] | None = None, max_pages: int = 5
    ) -> List[Dict[str, Any]]:
        """
        Scan GitHub for potential secrets and sensitive information.

        Args:
            search_terms (List[str]): Custom search terms to use
            max_pages (int): Maximum number of pages to search

        Returns:
            List of dictionaries containing found repositories and potential issues
        """
        # Check if GitHub token is provided
        if not self.github_token:
            print("❌ ERROR: GitHub token is REQUIRED for this script to work!")
            print("   GitHub Search API requires authentication for all searches.")
            print("   Please provide a token using --token option.")
            print("   Get a token at: https://github.com/settings/tokens")
            return []

        if search_terms is None:
            search_terms = ["sk-proj", ".env", "api_key", "secret"]

        results = []

        for term in search_terms:
            print(f"Searching for: {term}")

            for page in range(1, max_pages + 1):
                search_results = self.search_github(term, "code", page)

                # Check for errors
                if search_results.get("error"):
                    if search_results["error"] == "authentication_required":
                        print(f"   ❌ Authentication failed - check your token")
                        break
                    elif search_results["error"] == "rate_limit":
                        print(f"   ⚠️  Rate limit exceeded for '{term}'")
                        break
                    elif search_results["error"] == "invalid_query":
                        print(f"   ⚠️  Invalid query '{term}' - skipping")
                        break
                    else:
                        print(f"   ⚠️  Error with '{term}': {search_results['error']}")
                        break

                if not search_results.get("items"):
                    break

                for item in search_results["items"]:
                    repo_info = item.get("repository", {})
                    repo_full_name = repo_info.get("full_name")

                    if not repo_full_name:
                        continue

                    # Get detailed repository information
                    detailed_repo = self.analyze_repository(repo_full_name)

                    if detailed_repo:
                        result = {
                            "repository": {
                                "name": detailed_repo.get("name"),
                                "full_name": detailed_repo.get("full_name"),
                                "owner": detailed_repo.get("owner", {}).get("login"),
                                "description": detailed_repo.get("description"),
                                "url": detailed_repo.get("html_url"),
                                "language": detailed_repo.get("language"),
                                "stars": detailed_repo.get("stargazers_count"),
                                "forks": detailed_repo.get("forks_count"),
                                "created_at": detailed_repo.get("created_at"),
                                "updated_at": detailed_repo.get("updated_at"),
                                "size": detailed_repo.get("size"),
                                "default_branch": detailed_repo.get("default_branch"),
                            },
                            "file_info": {
                                "filename": item.get("name"),
                                "path": item.get("path"),
                                "url": item.get("html_url"),
                                "size": item.get("size"),
                            },
                            "search_term": term,
                            "potential_issues": [],
                            "severity": "medium",
                        }

                        # Analyze the file content for potential secrets
                        # Check text_matches from GitHub Search API
                        if item.get("text_matches"):
                            for text_match in item["text_matches"]:
                                content = text_match.get("fragment", "")
                                for (
                                    secret_type,
                                    patterns,
                                ) in self.secret_patterns.items():
                                    for pattern in patterns:
                                        if re.search(pattern, content, re.IGNORECASE):
                                            result["potential_issues"].append(
                                                {
                                                    "type": secret_type,
                                                    "pattern": pattern,
                                                    "description": f"Potential {secret_type} found in: {content[:100]}...",
                                                }
                                            )
                                            if secret_type in [
                                                "OpenAI API Key",
                                                "GitHub Token",
                                                "AWS Access Key",
                                            ]:
                                                result["severity"] = "high"
                        # Also check if the search term itself indicates a potential issue
                        elif term in ["sk-proj", "sk-", "ghp_", "AKIA", "sk_live"]:
                            result["potential_issues"].append(
                                {
                                    "type": "Potential Secret Pattern",
                                    "pattern": term,
                                    "description": f"Search term '{term}' found in repository",
                                }
                            )

                        # Add contact information if available
                        if detailed_repo.get("owner", {}).get("email"):
                            result["contact"] = {
                                "email": detailed_repo.get("owner", {}).get("email"),
                                "type": "owner",
                            }

                        results.append(result)

                # Rate limiting - be respectful
                time.sleep(1)

        return results

    def generate_report(
        self, results: List[Dict[str, Any]], output_file: str | None = None
    ) -> str:
        """
        Generate a comprehensive report of findings.

        Args:
            results (List[Dict]): Results from the scan
            output_file (str): Optional file to save the report

        Returns:
            String containing the formatted report
        """
        if not results:
            return "No potential security issues found."

        # Group by severity
        high_severity = [r for r in results if r["severity"] == "high"]
        medium_severity = [r for r in results if r["severity"] == "medium"]
        low_severity = [r for r in results if r["severity"] == "low"]

        report = f"""
# GitHub Secrets Scanner Report
Generated on: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
Total repositories scanned: {len(results)}

## Summary
- High Severity Issues: {len(high_severity)}
- Medium Severity Issues: {len(medium_severity)}
- Low Severity Issues: {len(low_severity)}

## High Severity Issues
"""

        for result in high_severity:
            report += f"""
### Repository: {result["repository"]["full_name"]}
- **Owner**: {result["repository"]["owner"]}
- **Description**: {result["repository"]["description"] or "No description"}
- **URL**: {result["repository"]["url"]}
- **Language**: {result["repository"]["language"]}
- **Stars**: {result["repository"]["stars"]}
- **Forks**: {result["repository"]["forks"]}
- **File**: {result["file_info"]["filename"]} ({result["file_info"]["path"]})
- **Search Term**: {result["search_term"]}
- **Potential Issues**: {", ".join([issue["type"] for issue in result["potential_issues"]])}
"""

            if result.get("contact"):
                report += f"- **Contact**: {result['contact']['email']} ({result['contact']['type']})\n"

            report += "\n---\n"

        if medium_severity:
            report += "\n## Medium Severity Issues\n"
            for result in medium_severity[:10]:  # Show first 10
                report += f"- {result['repository']['full_name']}: {', '.join([issue['type'] for issue in result['potential_issues']])}\n"

        if output_file:
            with open(output_file, "w", encoding="utf-8") as f:
                f.write(report)
            print(f"Report saved to: {output_file}")

        return report

    def export_to_json(self, results: List[Dict[str, Any]], output_file: str) -> None:
        """
        Export results to JSON format for further processing.

        Args:
            results (List[Dict]): Results from the scan
            output_file (str): Output file path
        """
        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(results, f, indent=2, default=str)
        print(f"Results exported to JSON: {output_file}")


def main():
    parser = argparse.ArgumentParser(
        description="GitHub Secrets Scanner - Find potential security issues in public repositories"
    )
    parser.add_argument(
        "--token",
        "-t",
        required=True,
        help="GitHub personal access token (REQUIRED - GitHub Search API needs authentication)",
    )
    parser.add_argument(
        "--search-terms",
        "-s",
        nargs="+",
        default=["sk-proj", ".env", "api_key", "secret"],
        help="Custom search terms to scan for",
    )
    parser.add_argument(
        "--max-pages",
        "-p",
        type=int,
        default=5,
        help="Maximum number of pages to search per term",
    )
    parser.add_argument(
        "--output",
        "-o",
        default="github_secrets_report.md",
        help="Output file for the report (Markdown format)",
    )
    parser.add_argument("--json", "-j", help="Export results to JSON file")
    parser.add_argument(
        "--quiet", "-q", action="store_true", help="Suppress verbose output"
    )

    args = parser.parse_args()

    # Token is now required, so this check is redundant but kept for clarity
    if not args.token:
        print("❌ ERROR: GitHub token is REQUIRED!")
        print("   GitHub Search API requires authentication for all searches.")
        print("   Please provide a token using --token option.")
        print("   Get a token at: https://github.com/settings/tokens")
        sys.exit(1)

    # Initialize scanner
    scanner = GitHubSecretsScanner(args.token)

    if not args.quiet:
        print("🔍 GitHub Secrets Scanner Starting...")
        print(f"Searching for: {', '.join(args.search_terms)}")
        print(f"Max pages per search: {args.max_pages}")
        print()

    # Perform scan
    results = scanner.scan_for_secrets(args.search_terms, args.max_pages)

    if not args.quiet:
        print(f"\n✅ Scan completed! Found {len(results)} potential issues.")

    # Generate report
    report = scanner.generate_report(results, args.output)

    if not args.quiet:
        print("\n📊 Report Summary:")
        print(report)

    # Export to JSON if requested
    if args.json:
        scanner.export_to_json(results, args.json)

    if not args.quiet:
        print(f"\n🎯 Next Steps:")
        print("1. Review the generated report for high-severity issues")
        print("2. Contact repository owners about potential security concerns")
        print("3. Consider contributing to their security by opening issues")
        print("4. Share security best practices with the community")


if __name__ == "__main__":
    main()
