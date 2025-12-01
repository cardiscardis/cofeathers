"""
Quick setup test to verify installation
"""

import sys
import os

def test_imports():
    """Test that all required packages are installed"""
    print("Testing imports...")
    
    try:
        import google.genai
        print("✅ google-genai installed")
    except ImportError:
        print("❌ google-genai not found. Run: pip install google-genai")
        return False
    
    try:
        import fastapi
        print("✅ fastapi installed")
    except ImportError:
        print("❌ fastapi not found. Run: pip install fastapi")
        return False
    
    try:
        import pydantic
        print("✅ pydantic installed")
    except ImportError:
        print("❌ pydantic not found. Run: pip install pydantic")
        return False
    
    try:
        import geopy
        print("✅ geopy installed")
    except ImportError:
        print("❌ geopy not found. Run: pip install geopy")
        return False
    
    try:
        from dotenv import load_dotenv
        print("✅ python-dotenv installed")
    except ImportError:
        print("❌ python-dotenv not found. Run: pip install python-dotenv")
        return False
    
    return True


def test_env():
    """Test environment configuration"""
    print("\nTesting environment configuration...")
    
    from dotenv import load_dotenv
    load_dotenv()
    
    api_key = os.getenv("GOOGLE_API_KEY")
    
    if not api_key:
        print("❌ GOOGLE_API_KEY not found in .env file")
        print("\nTo fix:")
        print("1. Copy .env.example to .env")
        print("2. Add your Google API key to .env")
        print("3. Get a key at: https://makersuite.google.com/app/apikey")
        return False
    
    if api_key == "your_google_api_key_here":
        print("❌ GOOGLE_API_KEY is still the default value")
        print("\nPlease update .env with your actual API key")
        print("Get one at: https://makersuite.google.com/app/apikey")
        return False
    
    print(f"✅ GOOGLE_API_KEY found (length: {len(api_key)})")
    return True


def test_agents():
    """Test that agents can be imported"""
    print("\nTesting agent imports...")
    
    try:
        from agents.security_agent import SecurityAgent
        print("✅ SecurityAgent imported")
    except Exception as e:
        print(f"❌ SecurityAgent import failed: {e}")
        return False
    
    try:
        from agents.community_agent import CommunityAgent
        print("✅ CommunityAgent imported")
    except Exception as e:
        print(f"❌ CommunityAgent import failed: {e}")
        return False
    
    try:
        from agents.election_agent import ElectionAgent
        print("✅ ElectionAgent imported")
    except Exception as e:
        print(f"❌ ElectionAgent import failed: {e}")
        return False
    
    try:
        from agents.proximity_agent import ProximityAgent
        print("✅ ProximityAgent imported")
    except Exception as e:
        print(f"❌ ProximityAgent import failed: {e}")
        return False
    
    return True


def main():
    """Run all tests"""
    print("=" * 60)
    print("  Community Security Platform - Setup Test")
    print("=" * 60)
    
    all_passed = True
    
    # Test imports
    if not test_imports():
        all_passed = False
        print("\n⚠️  Some packages are missing. Install them with:")
        print("   pip install -r requirements.txt")
    
    # Test environment
    if not test_env():
        all_passed = False
    
    # Test agents
    if not test_agents():
        all_passed = False
    
    print("\n" + "=" * 60)
    if all_passed:
        print("✅ All tests passed! You're ready to go!")
        print("\nNext steps:")
        print("1. Run the demo: python demo.py")
        print("2. Start the API: python main.py")
        print("3. Visit http://localhost:8000/docs")
    else:
        print("❌ Some tests failed. Please fix the issues above.")
        print("\nFor help, check:")
        print("- QUICKSTART.md for setup instructions")
        print("- README_NEW.md for full documentation")
    print("=" * 60)
    
    return all_passed


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
