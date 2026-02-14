# GitHub Secrets Scanner 🔍

A powerful Python tool to help identify repositories that might contain sensitive information like API keys, environment variables, or other secrets in public GitHub repositories. This tool is designed to help security researchers and developers identify accidental exposure of secrets and notify repository owners.

## 📖 Related Article
Read the full story and guide behind this tool: [The $100K Mistake: How One Exposed API Key Cost a Startup Everything](https://dev.to/azeem_shafeeq/the-100k-mistake-how-one-exposed-api-key-cost-a-startup-everything-3e03)

## 🚀 Features

- **Comprehensive Secret Detection**: Searches for various types of secrets including:
  - OpenAI API keys (sk-proj, sk-*)
  - GitHub tokens
  - AWS access keys
  - Environment variables
  - Database credentials
  - Private keys
  - JWT tokens

- **Repository Intelligence**: Gathers detailed information about repositories including:
  - Owner details and contact information
  - Repository statistics (stars, forks, language)
  - File paths where secrets were found
  - Severity assessment

- **Multiple Output Formats**: 
  - Markdown report for easy reading
  - JSON export for further processing
  - Console output with progress tracking

- **Rate Limit Handling**: Automatically handles GitHub API rate limits
- **Customizable Search**: Configurable search terms and page limits

## 📋 Prerequisites

- Python 3.7+
- **GitHub Personal Access Token (REQUIRED)**

## 🛠️ Installation

1. **Clone or download the script:**
   ```bash
   # If you have the script files directly
   # No need to clone anything
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Get a GitHub Personal Access Token (REQUIRED):**
   - Go to [GitHub Settings > Developer settings > Personal access tokens](https://github.com/settings/tokens)
   - Generate a new token with `public_repo` scope
   - Copy the token for use with the script
   - **Note**: GitHub Search API requires authentication for all searches

## 🎯 Usage

### Basic Usage

```bash
# Run with default search terms (sk-proj, .env, api_key, secret)
python github_secrets_scanner.py --token YOUR_GITHUB_TOKEN

# Run with custom search terms
python github_secrets_scanner.py --token YOUR_GITHUB_TOKEN --search-terms "password" "token" "secret_key"

# Run with GitHub token (always required)
python github_secrets_scanner.py --token YOUR_GITHUB_TOKEN
```

### Advanced Usage

```bash
# Search for specific terms with custom page limit
python github_secrets_scanner.py \
  --search-terms "sk-proj" "OPENAI_API_KEY" ".env" \
  --max-pages 10 \
  --output detailed_report.md \
  --json results.json

# Quiet mode for automated runs
python github_secrets_scanner.py --quiet --token YOUR_TOKEN
```

### Command Line Options

| Option | Short | Description | Default |
|--------|-------|-------------|---------|
| `--token` | `-t` | **GitHub personal access token (REQUIRED)** | None |
| `--search-terms` | `-s` | Custom search terms to scan for | `["sk-proj", ".env", "api_key", "secret"]` |
| `--max-pages` | `-p` | Maximum pages to search per term | 5 |
| `--output` | `-o` | Output file for Markdown report | `github_secrets_report.md` |
| `--json` | `-j` | Export results to JSON file | None |
| `--quiet` | `-q` | Suppress verbose output | False |

## 📊 Output

### Markdown Report
The script generates a comprehensive Markdown report with:
- Summary of findings by severity
- Detailed repository information
- Contact information when available
- File paths where issues were found

### JSON Export
For programmatic processing, results can be exported to JSON containing:
- Repository metadata
- File information
- Potential security issues
- Severity assessments
- Contact details

## 🔍 What It Searches For

### High Severity
- **OpenAI API Keys**: `sk-*` patterns
- **GitHub Tokens**: `ghp_*`, `gho_*`, etc.
- **AWS Access Keys**: `AKIA*` patterns

### Medium Severity
- **Environment Variables**: `.env` files, `process.env.*`
- **API Keys**: Generic patterns like `api_key`, `secret_key`
- **Database URLs**: Connection strings

### Low Severity
- **Configuration Files**: Various config patterns
- **Generic Secrets**: Common secret-related terms

## ⚠️ Important Notes

1. **Rate Limiting**: Without a GitHub token, you're limited to 60 requests/hour. With a token, you get 5,000 requests/hour.

2. **Ethical Use**: This tool is designed to help improve security, not exploit vulnerabilities. Always:
   - Contact repository owners privately
   - Follow responsible disclosure practices
   - Don't use found secrets maliciously

3. **False Positives**: The tool may generate false positives. Always verify findings before reporting.

4. **Legal Compliance**: Ensure your use complies with GitHub's Terms of Service and applicable laws.

## 🚨 Example Output

```
🔍 GitHub Secrets Scanner Starting...
Searching for: sk-proj, .env, api_key, secret
Max pages per search: 5

Searching for: sk-proj
Searching for: .env
Searching for: api_key
Searching for: secret

✅ Scan completed! Found 15 potential issues.

📊 Report Summary:

# GitHub Secrets Scanner Report
Generated on: 2024-01-15 14:30:25
Total repositories scanned: 15

## Summary
- High Severity Issues: 3
- Medium Severity Issues: 8
- Low Severity Issues: 4

## High Severity Issues

### Repository: username/project-name
- **Owner**: username
- **Description**: Sample project description
- **URL**: https://github.com/username/project-name
- **Language**: Python
- **Stars**: 42
- **Forks**: 5
- **File**: config.py (src/config.py)
- **Search Term**: sk-proj
- **Potential Issues**: OpenAI API Key
- **Contact**: user@example.com (owner)
```

## 🤝 Contributing

Feel free to contribute by:
- Adding new secret patterns
- Improving the reporting format
- Adding new search capabilities
- Fixing bugs or improving performance

## 📝 License

This tool is provided for educational and security research purposes. Use responsibly and in accordance with applicable laws and terms of service.

## 🆘 Support

If you encounter issues:
1. Check that you have the required dependencies installed
2. Verify your GitHub token has the correct permissions
3. Check GitHub's API status page for any service issues
4. Review the error messages for specific guidance

## 🔐 Security Best Practices

When using this tool, remember to:
- Never commit secrets to version control
- Use environment variables for sensitive data
- Implement proper secret management
- Regularly audit your repositories
- Use pre-commit hooks to prevent accidental commits
- Consider using tools like GitGuardian or TruffleHog

---

**Disclaimer**: This tool is for security research and educational purposes. Always follow responsible disclosure practices and respect repository owners' privacy and security.
