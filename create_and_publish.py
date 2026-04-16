#!/usr/bin/env python3
"""
GitHub Repository Creator and Publisher
Creates a new repository on GitHub and pushes code using GitHub API
"""

import subprocess
import sys
import json
import os
from urllib.request import urlopen, Request
from urllib.error import HTTPError

def run_command(cmd, shell=False):
    """Run shell command"""
    try:
        result = subprocess.run(cmd, shell=shell, capture_output=True, text=True, timeout=30)
        return result.returncode, result.stdout.strip(), result.stderr.strip()
    except Exception as e:
        return 1, "", str(e)

def create_repo_via_api(username, repo_name, token):
    """Create GitHub repository using API"""
    url = "https://api.github.com/user/repos"
    data = json.dumps({
        "name": repo_name,
        "description": "AI-powered Quantity Surveyor Assistant with Groq API",
        "public": True,
        "auto_init": False
    }).encode('utf-8')
    
    headers = {
        "Authorization": f"token {token}",
        "Accept": "application/vnd.github.v3+json",
        "Content-Type": "application/json"
    }
    
    req = Request(url, data=data, headers=headers, method='POST')
    
    try:
        response = urlopen(req)
        result = json.loads(response.read().decode())
        return True, result
    except HTTPError as e:
        error_data = json.loads(e.read().decode())
        return False, error_data

def main():
    print("=" * 60)
    print("GitHub Repository Creator & Publisher")
    print("=" * 60)
    print()
    
    username = "telemy77"
    repo_name = "QuantitySurveyorAssistant"
    
    print(f"Username: {username}")
    print(f"Repository: {repo_name}")
    print()
    
    # Check for GitHub token
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    
    if not token:
        print("⚠️  No GitHub token found in environment variables.")
        print()
        print("To create the repository automatically, you need a Personal Access Token:")
        print("1. Go to: https://github.com/settings/tokens")
        print("2. Click 'Generate new token (classic)'")
        print("3. Select scope: 'repo' (Full control of private repositories)")
        print("4. Copy the token")
        print()
        print("Then set it as an environment variable:")
        print('  set GH_TOKEN=your_token_here')
        print()
        print("For now, proceeding with manual repository creation...")
        print()
        return proceed_with_git_push()
    
    print("🔐 Using GitHub token from environment...")
    print()
    
    # Try to create repository
    print(f"📦 Creating repository: {repo_name}...")
    success, result = create_repo_via_api(username, repo_name, token)
    
    if success:
        print("✅ Repository created successfully!")
        print()
        repo_url = result.get("html_url", f"https://github.com/{username}/{repo_name}")
        print(f"Repository URL: {repo_url}")
        print()
    else:
        error_msg = result.get("message", "Unknown error")
        if "already exists" in error_msg.lower():
            print("ℹ️  Repository already exists")
        else:
            print(f"❌ Error: {error_msg}")
        print()
    
    return proceed_with_git_push()

def proceed_with_git_push():
    """Push code to GitHub using git"""
    print("📤 Pushing code to GitHub...")
    print()
    
    os.chdir("C:\\QuantitySurveyorAssistant")
    
    # Configure git
    run_command('git config --global user.name "telemy77"')
    run_command('git config --global user.email "telemy77@github.com"')
    
    # Ensure main branch
    run_command("git branch -M main", shell=True)
    
    # Push
    code, stdout, stderr = run_command("git push -u origin main", shell=True)
    
    print(stdout)
    if stderr:
        print(stderr)
    
    print()
    
    if code == 0 or "everything up-to-date" in stdout.lower():
        print("=" * 60)
        print("✅ SUCCESS!")
        print("=" * 60)
        print()
        print(f"Your repository is live at:")
        print(f"https://github.com/telemy77/{repo_name}")
        print()
        return 0
    elif "repository not found" in stderr.lower():
        print("=" * 60)
        print("⚠️  Repository not found on GitHub")
        print("=" * 60)
        print()
        print("Please create the repository manually:")
        print("1. Go to https://github.com/new")
        print(f"2. Repository name: {repo_name}")
        print("3. Visibility: Public")
        print("4. DO NOT initialize with files")
        print("5. Click 'Create repository'")
        print()
        print("Then run: git push -u origin main")
        return 1
    else:
        print("=" * 60)
        print("⚠️  There was an issue")
        print("=" * 60)
        print()
        print(f"Repository: https://github.com/telemy77/{repo_name}")
        return 1

if __name__ == "__main__":
    repo_name = "QuantitySurveyorAssistant"
    exit_code = main()
    sys.exit(exit_code)
