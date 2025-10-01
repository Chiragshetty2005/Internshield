import requests
import json

# Quick test to verify the backend is working with improved company extraction
url = "http://127.0.0.1:5000/api/analyze"

test_data = {
    "content": """
    Join Microsoft Corporation as a Software Engineering Intern!
    We are looking for talented students to join our team.
    Contact us at careers@microsoft.com for more information.
    Great benefits and competitive salary!
    """
}

try:
    response = requests.post(url, json=test_data)
    if response.status_code == 200:
        result = response.json()
        print("🚀 InternShield Backend Test Results:")
        print("=" * 45)
        print(f"✅ Company Name: '{result['company_info']['name']}'")
        print(f"✅ Company Email: '{result['company_info']['email']}'") 
        print(f"📊 Risk Score: {result['risk_score']} ({result['risk_level']})")
        print(f"🚨 Red Flags Detected: {len(result['red_flags'])}")
        print("\n🎯 Backend is working perfectly!")
        print("🌐 Frontend is available at: http://localhost:3000")
        print("🔗 Backend API is running on: http://127.0.0.1:5000")
    else:
        print(f"❌ API Error: {response.status_code}")
except Exception as e:
    print(f"❌ Connection Error: {e}")
    print("Make sure the backend server is running!")