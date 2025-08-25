# 🚀 GitHub Secrets Scanner - Project Summary

## 🎯 **Purpose**
A Python tool to help identify public GitHub repositories containing sensitive information like API keys, environment variables, or other secrets. Designed to help security researchers and developers identify accidental exposure of secrets and notify repository owners.

## 📁 **File Structure**
```
github-scraping/
├── github_secrets_scanner.py    # Main scanner script (REQUIRES TOKEN)
├── requirements.txt             # Python dependencies
├── README.md                   # Comprehensive documentation
├── GETTING_STARTED.md          # Quick start guide
├── PROJECT_SUMMARY.md          # This overview file
├── config.json                 # Configuration template
├── example_usage.py            # Basic usage examples
├── demo_with_token.py          # Full-featured examples with token
└── quick_start.sh              # Setup automation script
```

## ⚡ **Quick Start**
1. **Install dependencies**: `pip install -r requirements.txt`
2. **Get GitHub token**: Visit https://github.com/settings/tokens
3. **Run scanner**: `python3 github_secrets_scanner.py --token YOUR_TOKEN`

## 🔑 **IMPORTANT: Token Required**
- **GitHub Personal Access Token is MANDATORY**
- GitHub Search API requires authentication for all searches
- Without token: Script will exit with error
- With token: 5,000 requests/hour vs 60 requests/hour

## 🚀 **Key Features**
- **Secret Detection**: OpenAI API keys, GitHub tokens, AWS credentials, environment variables
- **Repository Intelligence**: Owner details, statistics, file paths
- **Multiple Outputs**: Markdown reports, JSON exports
- **Rate Limit Handling**: Automatic API rate limit management
- **Customizable**: Configurable search terms and page limits

## 📊 **Usage Examples**

### Basic Scan
```bash
python3 github_secrets_scanner.py --token YOUR_TOKEN
```

### Custom Search
```bash
python3 github_secrets_scanner.py \
  --token YOUR_TOKEN \
  --search-terms "sk-proj" ".env" "api_key" \
  --max-pages 10 \
  --output my_report.md \
  --json results.json
```

### Different Secret Types
```bash
# OpenAI API keys
python3 github_secrets_scanner.py --token YOUR_TOKEN --search-terms "sk-proj" "sk-"

# GitHub tokens
python3 github_secrets_scanner.py --token YOUR_TOKEN --search-terms "ghp_" "gho_"

# AWS credentials
python3 github_secrets_scanner.py --token YOUR_TOKEN --search-terms "AKIA" "aws_secret"

# Environment files
python3 github_secrets_scanner.py --token YOUR_TOKEN --search-terms ".env" "config.env"
```

## ⚠️ **Important Notes**
- **Token Required**: Cannot run without GitHub token
- **Rate Limits**: Respect GitHub API limits (5K/hour with token)
- **Ethical Use**: Only scan public repositories, notify owners responsibly
- **Legal Compliance**: Ensure compliance with GitHub's Terms of Service

## 🎯 **Next Steps**
1. Get your GitHub token
2. Run a test scan with `--max-pages 1`
3. Review results and adjust search terms
4. Run comprehensive scans for security audits
5. Contact repository owners about found issues
