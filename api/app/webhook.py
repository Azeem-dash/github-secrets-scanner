import os
import json
from datetime import datetime
from flask import Flask, request, jsonify
from github import Github
from app.github_client import GitHubClient
from scanner import SecretScanner
import hmac
import hashlib

app = Flask(__name__)

# Load GitHub token for direct API access
GITHUB_TOKEN = None
token_path = os.path.join(os.path.dirname(__file__), '../../token.txt')
if os.path.exists(token_path):
    with open(token_path, 'r') as f:
        GITHUB_TOKEN = f.read().strip()

# Constants for GitHub App
APP_ID = int(os.environ.get('GITHUB_APP_ID', 0))
PRIVATE_KEY = os.environ.get('GITHUB_PRIVATE_KEY', '')
WEBHOOK_SECRET = os.environ.get('WEBHOOK_SECRET', '')

# Initialize services
github_client = GitHubClient(APP_ID, PRIVATE_KEY) if APP_ID and PRIVATE_KEY else None
scanner = SecretScanner()

# In-memory storage for scan results (replace with DB in production)
scan_history = []

def verify_signature(payload: bytes, signature: str) -> bool:
    """Validate that the webhook actually came from GitHub."""
    if not signature or not WEBHOOK_SECRET:
        return False
    
    expected = hmac.new(
        WEBHOOK_SECRET.encode(),
        msg=payload,
        digestmod=hashlib.sha256
    ).hexdigest()
    
    return hmac.compare_digest(f"sha256={expected}", signature)

@app.route('/webhook', methods=['POST'])
def handle_github_webhook():
    signature = request.headers.get('X-Hub-Signature-256')
    if not verify_signature(request.data, signature):
        return jsonify({'error': 'Unauthorized signature'}), 401

    payload = request.json
    event_type = request.headers.get('X-GitHub-Event')

    if event_type == 'pull_request':
        action = payload.get('action')
        if action in ['opened', 'synchronize']:
            installation_id = payload['installation']['id']
            repo_full_name = payload['repository']['full_name']
            pr_number = payload['pull_request']['number']
            
            repo = github_client.get_repo_client(installation_id, repo_full_name)
            pr = repo.get_pull(pr_number)
            
            # Simplified diff fetching for MVP
            diff_text = ""
            for file in pr.get_files():
                if file.patch:
                    diff_text += file.patch
            
            comment = scanner.scan_diff(diff_text)
            
            # Store scan result
            scan_history.append({
                'repo': repo_full_name,
                'pr_number': pr_number,
                'status': 'flagged' if comment else 'clean',
                'findings': [],  # Would parse from comment
                'timestamp': datetime.now().isoformat(),
            })
            
            if comment:
                pr.create_issue_comment(comment)
                return jsonify({'status': 'secrets_found', 'comment_posted': True})
            
            return jsonify({'status': 'clean'})

    return jsonify({'status': 'ignored'})

@app.route('/api/scan', methods=['POST'])
def scan_diff():
    """Direct API endpoint for scanning diffs"""
    try:
        data = request.get_json()
        diff_text = data.get('diff', '')
        
        if not diff_text:
            return jsonify({'error': 'No diff provided'}), 400
        
        comment = scanner.scan_diff(diff_text)
        
        return jsonify({
            'success': True,
            'comment': comment,
            'has_findings': comment is not None
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/organizations', methods=['GET'])
def get_organizations():
    """Fetch user's GitHub organizations"""
    try:
        if not GITHUB_TOKEN:
            return jsonify({'error': 'No GitHub token configured'}), 401
        
        g = Github(GITHUB_TOKEN)
        user = g.get_user()
        
        orgs = []
        
        # Add user's personal account
        orgs.append({
            'name': user.login,
            'repos': user.public_repos + user.total_private_repos,
            'plan': 'Personal',
            'status': 'Active',
            'avatar_url': user.avatar_url,
        })
        
        # Add organizations
        for org in user.get_orgs():
            orgs.append({
                'name': org.login,
                'repos': org.public_repos,
                'plan': 'Organization',
                'status': 'Active',
                'avatar_url': org.avatar_url,
            })
        
        return jsonify({'organizations': orgs})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/scans/recent', methods=['GET'])
def get_recent_scans():
    """Get recent scan history"""
    try:
        # Return stored scan history
        # In production, this would query a database
        return jsonify({'scans': scan_history[-20:]})  # Last 20 scans
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/repositories', methods=['GET'])
def get_repositories():
    """Fetch user's repositories"""
    try:
        if not GITHUB_TOKEN:
            return jsonify({'error': 'No GitHub token configured'}), 401
        
        g = Github(GITHUB_TOKEN)
        user = g.get_user()
        
        repos = []
        for repo in user.get_repos()[:10]:  # Limit to 10 for demo
            repos.append({
                'name': repo.full_name,
                'private': repo.private,
                'language': repo.language,
                'stars': repo.stargazers_count,
                'url': repo.html_url,
            })
        
        return jsonify({'repositories': repos})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'github_token_configured': GITHUB_TOKEN is not None,
        'scan_history_count': len(scan_history),
    })

# CORS support for local development
@app.after_request
def add_cors_headers(response):
    response.headers['Access-Control-Allow-Origin'] = '*'
    response.headers['Access-Control-Allow-Headers'] = 'Content-Type'
    response.headers['Access-Control-Allow-Methods'] = 'GET, POST, OPTIONS'
    return response

if __name__ == '__main__':
    print(f"🚀 SecretGuard API starting...")
    print(f"✅ GitHub Token: {'Configured' if GITHUB_TOKEN else 'Not configured'}")
    app.run(host='0.0.0.0', port=8080, debug=True)
