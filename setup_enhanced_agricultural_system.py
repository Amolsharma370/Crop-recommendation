
# setup_enhanced_agricultural_system.py - Final setup script
import subprocess
import sys
import os
import platform

def print_header():
    """Print the setup header"""
    print("🌾" + "=" * 68 + "🌾")
    print("  ENHANCED AGRICULTURAL ASSISTANT - COMPLETE SETUP")
    print("🌾" + "=" * 68 + "🌾")
    print()
    print("🚀 NEW ENHANCED FEATURES:")
    print("✅ Complete crop roadmaps with detailed planting schedules")
    print("✅ Fertilizer recommendations with costs and application timing")
    print("✅ Seed variety suggestions with pricing information")
    print("✅ Comprehensive cost analysis and profit calculations")
    print("✅ Voice chat with speech-to-text input")
    print("✅ Text-to-speech voice responses")
    print("✅ Enhanced text assistance with farming expertise")
    print("✅ Quick query buttons for common farming questions")
    print("✅ Multi-tab results (Overview/Schedule/Costs/Varieties)")
    print("✅ Market information and risk assessment")
    print("✅ Multilingual support (English/Hindi)")
    print()

def install_requirements():
    """Install all required packages"""
    print("📦 Installing required packages...")

    # Core packages
    core_packages = [
        "flask",
        "flask-cors", 
        "scikit-learn",
        "numpy",
        "pandas",
        "requests",
        "pillow"
    ]

    success_count = 0
    for package in core_packages:
        try:
            subprocess.run([sys.executable, "-m", "pip", "install", package], 
                         check=True, capture_output=True, text=True)
            print(f"✅ Installed {package}")
            success_count += 1
        except subprocess.CalledProcessError:
            print(f"❌ Failed to install {package}")

    return success_count == len(core_packages)

def main():
    """Main setup function"""
    print_header()

    # Install packages
    if install_requirements():
        print("\n✅ All packages installed successfully!")
    else:
        print("\n⚠️ Some packages failed to install.")

    print("\n🚀 STARTUP INSTRUCTIONS:")
    print("1. Start server: python enhanced_agricultural_system_with_roadmap.py")
    print("2. Open browser: http://localhost:5000")
    print("3. Test system: python test_enhanced_agricultural_system.py")
    print("4. Mobile app: python enhanced_mobile_app_with_roadmap.py")
    print("\n🌾 Ready to start farming with AI! 🚜")

if __name__ == "__main__":
    main()
