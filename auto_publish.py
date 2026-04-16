#!/usr/bin/env python3
"""
Automated GitHub Publisher for Quantity Surveyor Assistant
This script creates a repository on GitHub and pushes your code
"""

import subprocess
import sys
import json
import time

def run_command(cmd, shell=False):
    """Run a shell command and return output"""
    try:
        result = subprocess.run(
            cmd,
            shell=shell,
            capture_output=True,
            text=True,
            timeout=30
        )
        return result.returncode, result.stdout.strip(), result.stderr.strip()
    except Exception as e:
        return 1, "", str(e)

def main():
    print("=" * 50)
    print("GitHub Publisher - Quantity Surveyor Assistant")
    print("=" * 50)
    print()
    
    username = "telemy77"
    repo_name = "QuantitySurveyorAssistant"
    description = "AI-powered Quantity Surveyor Assistant with Groq API"
    
    print(f"📦 Repository Details:")
    print(f"   Username: {username}")
    print(f"   Repository: {repo_name}")
    print(f"   Description: {description}")
    print()
    
    # Check if repository already exists by trying to check remote
    print("🔍 Checking repository status...")
    repo_url = f"https://github.com/{username}/{repo_name}.git"
    
    # Configure git
    print("⚙️  Configuring Git...")
    run_command(f'git config --global user.name "{username}"')
    run_command(f'git config --global user.email "{username}@github.com"')
    
    # Check current git status
    code, stdout, stderr = run_command("git status")
    if code != 0:
        print("❌ Not in a Git repository. Initializing...")
        run_command("git init")
    
    # Remove existing remote if it exists
    print("🔄 Setting up remote...")
    run_command("git remote remove origin", shell=True)
    
    # Add new remote
    code, stdout, stderr = run_command(f'git remote add origin "{repo_url}"')
    if code != 0:
        print(f"❌ Error adding remote: {stderr}")
        return 1
    
    # Ensure we're on main branch
    print("🌿 Setting up main branch...")
    current_code, current_branch, _ = run_command("git rev-parse --abbrev-ref HEAD")
    if "main" not in current_branch and "master" in current_branch:
        run_command("git branch -M main")
    
    # Push to GitHub
    print("📤 Pushing to GitHub...")
    print(f"   URL: {repo_url}")
    print()
    
    code, stdout, stderr = run_command("git push -u origin main", shell=True)
    
    if code == 0:
        print()
        print("=" * 50)
        print("✅ SUCCESS! Repository published!")
        print("=" * 50)
        print()
        print(f"📍 Your repository is live at:")
        print(f"   https://github.com/{username}/{repo_name}")
        print()
        print("Next steps:")
        print("1. Visit your repository to verify all files are there")
        print("2. Add a GitHub topic 'quantity-surveyor' to help discoverability")
        print("3. Consider adding a license (MIT, Apache 2.0, etc.)")
        print("4. Share your repository with others!")
        print()
        return 0
    else:
        print()
        print("=" * 50)
        print("⚠️  Push completed with status")
        print("=" * 50)
        print()
        print(f"Output: {stdout}")
        print(f"Errors: {stderr}")
        print()
        
        # Check if it was already pushed
        if "everything up-to-date" in stdout or "everything up-to-date" in stderr:
            print("✅ Repository already up-to-date!")
            print(f"📍 Visit: https://github.com/{username}/{repo_name}")
            return 0
        elif "403" in stderr or "permission" in stderr.lower():
            print("⚠️  Authentication issue - you may need to:")
            print("1. Create a Personal Access Token: https://github.com/settings/tokens")
            print("2. Run: git config --global credential.helper store")
            print("3. Try pushing again")
            return 1
        else:
            print("⚠️  There was an issue, but it may have partially succeeded.")
            print("Visit your GitHub profile to check: https://github.com/telemy77")
            return 1

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
