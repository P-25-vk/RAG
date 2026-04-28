#!/usr/bin/env python3
"""
Setup script for Smart Government Schemes AI Assistant
"""

import subprocess
import sys
import os

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e.stderr}")
        return False

def main():
    """Main setup function"""
    print("🏛️ Smart Government Schemes AI Assistant Setup")
    print("=" * 50)
    
    # Check Python version
    if sys.version_info < (3, 8):
        print("❌ Python 3.8+ is required")
        sys.exit(1)
    
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor} detected")
    
    # Install requirements
    if not run_command("pip install -r requirements.txt", "Installing Python dependencies"):
        print("❌ Failed to install dependencies. Please run manually: pip install -r requirements.txt")
        sys.exit(1)
    
    # Check if Ollama is available
    print("\n🔍 Checking Ollama installation...")
    try:
        subprocess.run(["ollama", "--version"], check=True, capture_output=True)
        print("✅ Ollama is installed")
        
        # Try to pull the model
        print("📥 Pulling Llama 3.2 model (this may take a while)...")
        if run_command("ollama pull llama3.2:latest", "Downloading Llama 3.2 model"):
            print("✅ Model downloaded successfully")
        else:
            print("⚠️ Model download failed. You can try manually: ollama pull llama3.2:latest")
            
    except FileNotFoundError:
        print("❌ Ollama not found. Please install Ollama from https://ollama.ai")
        print("   After installation, run: ollama pull llama3.2:latest")
    
    # Check dataset
    if os.path.exists("govt_schemes_100_dataset.pdf"):
        print("✅ Dataset file found")
    else:
        print("⚠️ Dataset file 'govt_schemes_100_dataset.pdf' not found")
        print("   Please ensure the PDF file is in the project directory")
    
    print("\n🎉 Setup completed!")
    print("\n🚀 To start the application:")
    print("   1. Make sure Ollama is running: ollama serve")
    print("   2. Run the app: streamlit run main_fixed.py")
    print("   3. Open your browser to: http://localhost:8501")

if __name__ == "__main__":
    main()