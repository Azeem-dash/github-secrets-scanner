# 🚀 Getting Started with GitHub Secrets Scanner

This guide will help you get up and running with the GitHub Secrets Scanner in just a few minutes.

## 📋 Quick Setup (5 minutes)

### 1. Install Dependencies
```bash
# Make sure you have Python 3.7+ installed
python3 --version

# Install required packages
pip3 install -r requirements.txt
```

### 2. Get a GitHub Token (REQUIRED)
- Go to [GitHub Settings > Developer settings > Personal access tokens](https://github.com/settings/tokens)
- Click "Generate new token (classic)"
- Give it a name like "Secrets Scanner"
- Select scopes: `public_repo` (minimum required)
- Copy the generated token
- **Note**: Token is required for GitHub Search API to work

### 3. Run Your First Scan
```bash
# Basic scan with token (REQUIRED)
python3 github_secrets_scanner.py --token YOUR_TOKEN_HERE

# Or set as environment variable
export GITHUB_TOKEN="your_token_here"
python3 github_secrets_scanner.py --token $GITHUB_TOKEN
```

## 🎯 Common Use Cases

### Scan for OpenAI API Keys
```bash
python3 github_secrets_scanner.py \
  --token YOUR_TOKEN \
  --search-terms "sk-proj" "OPENAI_API_KEY" \
  --max-pages 10 \
  --output openai_secrets_report.md
```

### Scan for Environment Files
```bash
python3 github_secrets_scanner.py \
  --token YOUR_TOKEN \
  --search-terms ".env" "environment" "config" \
  --max-pages 5 \
  --output env_files_report.md
```

### Comprehensive Security Scan
```bash
python3 github_secrets_scanner.py \
  --token YOUR_TOKEN \
  --search-terms "sk-proj" ".env" "api_key" "password" "token" \
  --max-pages 8 \
  --output security_audit_report.md \
  --json security_audit_results.json
```

## 🔧 Configuration Options

### Environment Variables
```bash
# Set your GitHub token
export GITHUB_TOKEN="your_token_here"

# Set custom output directory
export OUTPUT_DIR="/path/to/reports"
```

### Custom Search Terms
You can customize the search terms by editing `config.json` or using command line arguments:

```bash
# Use predefined categories from config
python3 github_secrets_scanner.py --token YOUR_TOKEN --search-terms "openai_secrets" "github_secrets"

# Custom terms
python3 github_secrets_scanner.py --token YOUR_TOKEN --search-terms "custom_pattern" "another_pattern"
```

## 📊 Understanding Output

### Markdown Report
- **High Severity**: Critical issues like API keys, tokens
- **Medium Severity**: Environment files, configuration issues
- **Low Severity**: Generic patterns, potential false positives

### JSON Export
- Repository metadata
- File information
- Potential security issues
- Contact details when available

## ⚠️ Important Notes

1. **Rate Limits**: 
   - Without token: 60 requests/hour
   - With token: 5,000 requests/hour

2. **Authentication**: GitHub Search API requires authentication for most searches

3. **Ethical Use**: Always follow responsible disclosure practices

4. **False Positives**: Verify findings before reporting

## 🆘 Troubleshooting

### Common Issues

**"Authentication required" error**
```bash
# Solution: Provide a GitHub token
python3 github_secrets_scanner.py --token YOUR_TOKEN
```

**"Rate limit exceeded" error**
```bash
# Solution: Wait for rate limit reset or use a token
# The script automatically handles this when possible
```

**"Invalid search query" error**
```bash
# Solution: Check your search terms for special characters
# Use simple, specific terms like "sk-proj" instead of "sk-*"
```

### Getting Help
```bash
# Show all available options
python3 github_secrets_scanner.py --help

# Run with verbose output
python3 github_secrets_scanner.py --token YOUR_TOKEN --search-terms "test"
```

## 🎉 Next Steps

1. **Run your first scan** with the examples above
2. **Customize search terms** in `config.json`
3. **Set up automated scanning** with cron jobs or GitHub Actions
4. **Contribute** by reporting bugs or suggesting improvements
5. **Share** security best practices with the community

## 🔗 Useful Resources

- [GitHub Personal Access Tokens](https://github.com/settings/tokens)
- [GitHub Search API Documentation](https://docs.github.com/en/rest/search)
- [Security Best Practices](https://docs.github.com/en/code-security/guides)
- [Responsible Disclosure](https://docs.github.com/en/code-security/security-advisories)

---

**Happy scanning! 🕵️‍♂️**

Remember: This tool is designed to help improve security, not exploit vulnerabilities. Always use responsibly and ethically.
