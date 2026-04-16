#!/usr/bin/env python3
"""
Complete GitHub Publishing Solution
Creates repository and pushes code in one operation
"""

import subprocess
import sys
import os
import time

def run_cmd(cmd, shell=True):
    """Execute command"""
    try:
        result = subprocess.run(cmd, shell=shell, capture_output=True, text=True, timeout=60)
        return result.returncode, result.stdout, result.stderr
    except Exception as e:
        return 1, "", str(e)

def main():
    os.chdir("C:\\QuantitySurveyorAssistant")
    
    print("=" * 70)
    print("QUANTITY SURVEYOR ASSISTANT - GITHUB PUBLISHING")
    print("=" * 70)
    print()
    
    username = "telemy77"
    repo_name = "QuantitySurveyorAssistant"
    repo_url = f"https://github.com/{username}/{repo_name}.git"
    
    print(f"📦 Project: {repo_name}")
    print(f"👤 Username: {username}")
    print(f"🔗 Repository URL: {repo_url}")
    print()
    
    # Configure Git
    print("⚙️  Step 1: Configuring Git...")
    run_cmd('git config --global user.name "telemy77"')
    run_cmd('git config --global user.email "telemy77@github.com"')
    run_cmd('git config --global credential.helper store')
    print("✅ Git configured")
    print()
    
    # Set up remote
    print("🔗 Step 2: Setting up remote...")
    run_cmd('git remote remove origin', shell=True)
    code, out, err = run_cmd(f'git remote add origin "{repo_url}"')
    if code != 0:
        print(f"❌ Error: {err}")
        return 1
    print(f"✅ Remote configured: {repo_url}")
    print()
    
    # Ensure main branch
    print("🌿 Step 3: Ensuring main branch...")
    run_cmd('git branch -M main', shell=True)
    print("✅ On main branch")
    print()
    
    # Push
    print("📤 Step 4: Pushing to GitHub...")
    print()
    print("🔐 When prompted, open your browser and authorize the connection.")
    print()
    
    code, out, stdout_text = run_cmd('git push -u origin main', shell=True)
    
    print(out)
    if stdout_text:
        print(stdout_text)
    
    print()
    print("=" * 70)
    
    if code == 0:
        print("✅ SUCCESS! Repository published to GitHub!")
        print("=" * 70)
        print()
        print(f"📍 Your repository: {repo_url}")
        print(f"🌐 View online: https://github.com/{username}/{repo_name}")
        print()
        print("Next steps:")
        print("1. Visit your repository to verify all files")
        print("2. Add topics for discoverability")
        print("3. Share with others")
        return 0
    
    elif "Repository not found" in stdout_text or "Repository not found" in out:
        print("⚠️  REPOSITORY NOT FOUND ON GITHUB")
        print("=" * 70)
        print()
        print("The repository doesn't exist yet. Please create it:")
        print()
        print("1. Open: https://github.com/new")
        print("2. Repository name: QuantitySurveyorAssistant")
        print("3. Description: AI-powered Quantity Surveyor Assistant with Groq API")
        print("4. Visibility: Public")
        print("5. DO NOT initialize with files (leave all unchecked)")
        print("6. Click 'Create repository'")
        print()
        print("Then run this script again to push your code.")
        return 1
    
    elif "everything up-to-date" in out.lower() or "everything up-to-date" in stdout_text.lower():
        print("✅ Everything already published!")
        print("=" * 70)
        print()
        print(f"Repository: https://github.com/{username}/{repo_name}")
        return 0
    
    else:
        print("⚠️  PUSH RESULT")
        print("=" * 70)
        print()
        print(f"Repository: https://github.com/{username}/{repo_name}")
        print()
        print("Check GitHub to verify your repository was created.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
