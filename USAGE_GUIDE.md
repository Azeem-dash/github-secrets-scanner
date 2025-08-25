# 🔑 GitHub Secrets Scanner - Usage Guide

## ⚠️ **IMPORTANT: Token Required**
**GitHub Personal Access Token is MANDATORY for all operations.**
- GitHub Search API requires authentication for all searches
- Without token: Script will exit with error
- With token: 5,000 requests/hour vs 60 requests/hour

## 🚀 **Basic Commands (All Require Token)**

### **1. Basic Scan with Default Terms**
```bash
python3 github_secrets_scanner.py --token YOUR_GITHUB_TOKEN
```

### **2. Custom Search Terms**
```bash
python3 github_secrets_scanner.py --token YOUR_GITHUB_TOKEN --search-terms "sk-proj" ".env" "api_key"
```

### **3. Control Search Depth**
```bash
# Quick scan (1 page = ~30 results)
python3 github_secrets_scanner.py --token YOUR_GITHUB_TOKEN --max-pages 1

# Deep scan (10 pages = ~300 results)
python3 github_secrets_scanner.py --token YOUR_GITHUB_TOKEN --max-pages 10
```

## 🔍 **Different Secret Types**

### **OpenAI API Keys**
```bash
python3 github_secrets_scanner.py --token YOUR_TOKEN --search-terms "sk-proj" "sk-" "sk_live"
```

### **GitHub Tokens**
```bash
python3 github_secrets_scanner.py --token YOUR_TOKEN --search-terms "ghp_" "gho_" "ghu_"
```

### **AWS Credentials**
```bash
python3 github_secrets_scanner.py --token YOUR_TOKEN --search-terms "AKIA" "aws_access_key" "aws_secret"
```

### **Environment Files**
```bash
python3 github_secrets_scanner.py --token YOUR_TOKEN --search-terms ".env" "config.env" "secrets.env"
```

### **Database Connections**
```bash
python3 github_secrets_scanner.py --token YOUR_TOKEN --search-terms "mongodb://" "postgresql://" "mysql://"
```

### **Private Keys**
```bash
python3 github_secrets_scanner.py --token YOUR_TOKEN --search-terms "-----BEGIN PRIVATE KEY-----" "-----BEGIN RSA PRIVATE KEY-----"
```

## 📊 **Output Options**

### **Generate Markdown Report**
```bash
# Save to custom filename
python3 github_secrets_scanner.py --token YOUR_TOKEN --search-terms "sk-proj" --output my_report.md

# Default report (github_secrets_report.md)
python3 github_secrets_scanner.py --token YOUR_TOKEN --search-terms "sk-proj"
```

### **Export to JSON**
```bash
# Export detailed results to JSON
python3 github_secrets_scanner.py --token YOUR_TOKEN --search-terms "sk-proj" --json results.json

# Both report and JSON
python3 github_secrets_scanner.py --token YOUR_TOKEN --search-terms "sk-proj" --output report.md --json data.json
```

## 🎯 **Practical Examples**

### **Quick Security Audit**
```bash
python3 github_secrets_scanner.py --token YOUR_TOKEN --search-terms "sk-proj" ".env" "api_key" --max-pages 2 --output quick_audit.md
```

### **Comprehensive Scan**
```bash
python3 github_secrets_scanner.py --token YOUR_TOKEN \
  --search-terms "sk-proj" "ghp_" "AKIA" ".env" "mongodb://" \
  --max-pages 10 \
  --output comprehensive_scan.md \
  --json detailed_results.json
```

### **Focus on Specific Technology**
```bash
# Python projects with secrets
python3 github_secrets_scanner.py --token YOUR_TOKEN --search-terms "sk-proj" "requirements.txt" --max-pages 5

# JavaScript/Node.js projects
python3 github_secrets_scanner.py --token YOUR_TOKEN --search-terms "sk-proj" "package.json" --max-pages 5
```

## 🔧 **Advanced Options**

### **Quiet Mode (No Progress Output)**
```bash
python3 github_secrets_scanner.py --token YOUR_TOKEN --search-terms "sk-proj" --quiet
```

### **Short Form Options**
```bash
python3 github_secrets_scanner.py -t YOUR_TOKEN -s "sk-proj" -p 5 -o report.md -j results.json
```

## 📋 **Command Line Options Summary**

| Option | Short | Description | Required |
|--------|-------|-------------|----------|
| `--token` | `-t` | **GitHub personal access token** | **YES** |
| `--search-terms` | `-s` | Custom search terms to scan for | No |
| `--max-pages` | `-p` | Maximum pages to search per term | No |
| `--output` | `-o` | Output file for Markdown report | No |
| `--json` | `-j` | Export results to JSON file | No |
| `--quiet` | `-q` | Suppress verbose output | No |

## 🚨 **Error Messages**

### **No Token Provided**
```bash
$ python3 github_secrets_scanner.py
usage: github_secrets_scanner.py [-h] --token TOKEN [--search-terms SEARCH_TERMS [SEARCH_TERMS ...]]
                                 [--max-pages MAX_PAGES] [--output OUTPUT] [--json JSON] [--quiet]
github_secrets_scanner.py: error: the following arguments are required: --token/-t
```

### **Invalid Token**
```bash
❌ Authentication failed - check your token
```

## 🎯 **Recommended Workflow**

1. **Get GitHub Token**
   - Visit: https://github.com/settings/tokens
   - Generate new token with `public_repo` scope

2. **Test with Small Scan**
   ```bash
   python3 github_secrets_scanner.py --token YOUR_TOKEN --search-terms "sk-proj" --max-pages 1
   ```

3. **Run Comprehensive Scan**
   ```bash
   python3 github_secrets_scanner.py --token YOUR_TOKEN --search-terms "sk-proj" --max-pages 10 --output sk_proj_scan.md
   ```

4. **Export for Analysis**
   ```bash
   python3 github_secrets_scanner.py --token YOUR_TOKEN --search-terms "sk-proj" --max-pages 10 --json sk_proj_data.json
   ```

## 🔗 **Help & Support**

```bash
# Show all available options
python3 github_secrets_scanner.py --help

# Check the documentation
cat README.md
cat GETTING_STARTED.md
```

## ⚠️ **Important Notes**

- **Token Required**: Cannot run without GitHub token
- **Rate Limits**: Respect GitHub API limits (5K/hour with token)
- **Ethical Use**: Only scan public repositories, notify owners responsibly
- **Legal Compliance**: Ensure compliance with GitHub's Terms of Service
- **Start Small**: Begin with `--max-pages 1` to test, then increase

---

**Remember**: This tool is for improving security, not exploiting vulnerabilities. Use responsibly and ethically! 🛡️
