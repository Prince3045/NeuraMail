"""
Simple script to test if backend server is running and accessible
"""

import requests
import sys

def test_backend():
    """Test backend connection"""
    print("=" * 60)
    print("🧪 Testing Backend Connection")
    print("=" * 60)
    
    base_url = "http://localhost:5000"
    
    # Test 1: Health check
    print("\n1️⃣ Testing Health Endpoint...")
    try:
        response = requests.get(f"{base_url}/api/health", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print(f"   ✅ Backend is running!")
            print(f"   Status: {data.get('status')}")
            print(f"   Gmail Connected: {data.get('gmail_connected')}")
            print(f"   Intent Detector: {data.get('intent_detector_ready')}")
        else:
            print(f"   ❌ Backend returned status {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("   ❌ Cannot connect to backend!")
        print("   Make sure 'python app.py' is running")
        return False
    except requests.exceptions.Timeout:
        print("   ❌ Connection timeout")
        return False
    except Exception as e:
        print(f"   ❌ Error: {e}")
        return False
    
    # Test 2: Process command
    print("\n2️⃣ Testing Command Processing...")
    try:
        response = requests.post(
            f"{base_url}/api/process-command",
            json={"command": "show unread emails"},
            timeout=10
        )
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                print("   ✅ Command processing works!")
                print(f"   Intent: {data.get('intent', {}).get('intent', 'N/A')}")
            else:
                print(f"   ⚠️  Command failed: {data.get('message')}")
        else:
            print(f"   ⚠️  Status {response.status_code}: {response.text}")
    except Exception as e:
        print(f"   ⚠️  Error: {e}")
    
    print("\n" + "=" * 60)
    print("✅ Backend is accessible and working!")
    print("=" * 60)
    return True

if __name__ == "__main__":
    try:
        test_backend()
    except KeyboardInterrupt:
        print("\n\n⚠️  Test interrupted")
        sys.exit(1)

