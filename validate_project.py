#!/usr/bin/env python3
"""
Project validation script for GitHub submission
"""

import os
import sys
import subprocess

def check_file_exists(filepath, description):
    """Check if a file exists"""
    if os.path.exists(filepath):
        print(f"✅ {description}: {filepath}")
        return True
    else:
        print(f"❌ {description} missing: {filepath}")
        return False

def check_directory_exists(dirpath, description):
    """Check if a directory exists"""
    if os.path.exists(dirpath) and os.path.isdir(dirpath):
        print(f"✅ {description}: {dirpath}")
        return True
    else:
        print(f"⚠️ {description} not found (will be created): {dirpath}")
        return False

def validate_requirements():
    """Validate requirements.txt content"""
    try:
        with open('requirements.txt', 'r') as f:
            content = f.read()
            required_packages = [
                'langchain', 'langchain-community', 'langchain-text-splitters',
                'langchain-ollama', 'langchain-chroma', 'chromadb', 
                'pypdf', 'streamlit', 'ollama'
            ]
            
            missing = []
            for package in required_packages:
                if package not in content:
                    missing.append(package)
            
            if not missing:
                print("✅ All required packages in requirements.txt")
                return True
            else:
                print(f"❌ Missing packages in requirements.txt: {missing}")
                return False
    except FileNotFoundError:
        print("❌ requirements.txt not found")
        return False

def main():
    """Main validation function"""
    print("🏛️ Smart Government Schemes AI - Project Validation")
    print("=" * 55)
    
    all_good = True
    
    # Check essential files
    print("\n📁 Checking Essential Files:")
    all_good &= check_file_exists("main_fixed.py", "Main application")
    all_good &= check_file_exists("main.py", "Alternative version")
    all_good &= check_file_exists("govt_schemes_100_dataset.pdf", "Dataset")
    all_good &= check_file_exists("requirements.txt", "Dependencies")
    all_good &= check_file_exists("README.md", "Documentation")
    all_good &= check_file_exists("LICENSE", "License file")
    all_good &= check_file_exists(".gitignore", "Git ignore")
    all_good &= check_file_exists("setup.py", "Setup script")
    
    # Check directories
    print("\n📂 Checking Directories:")
    check_directory_exists("chroma_db", "Vector database")
    check_directory_exists("venv", "Virtual environment")
    
    # Validate requirements
    print("\n📦 Validating Dependencies:")
    all_good &= validate_requirements()
    
    # Check Python version
    print(f"\n🐍 Python Version: {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}")
    if sys.version_info >= (3, 8):
        print("✅ Python version is compatible")
    else:
        print("❌ Python 3.8+ required")
        all_good = False
    
    # Check Git status
    print("\n📋 Git Status:")
    try:
        result = subprocess.run(["git", "status", "--porcelain"], 
                              capture_output=True, text=True, check=True)
        if result.stdout.strip():
            print("⚠️ Uncommitted changes detected")
            print("   Run 'git status' to see changes")
        else:
            print("✅ No uncommitted changes")
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("⚠️ Not a git repository or git not available")
    
    # Final assessment
    print("\n" + "=" * 55)
    if all_good:
        print("🎉 PROJECT READY FOR GITHUB SUBMISSION!")
        print("\n📋 Next Steps:")
        print("   1. git add .")
        print("   2. git commit -m 'Ready for submission'")
        print("   3. git push origin main")
        print("   4. Share your GitHub repository link")
    else:
        print("❌ PROJECT NEEDS ATTENTION")
        print("   Please fix the issues above before submission")
    
    print("\n🔗 Repository should include:")
    print("   • Clear README with setup instructions")
    print("   • Working RAG implementation")
    print("   • All required dependencies")
    print("   • Proper project structure")
    print("   • MIT License")

if __name__ == "__main__":
    main()