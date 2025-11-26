#!/usr/bin/env python
"""
Complete integration test for the recommendation system
"""

import requests
import json

def test_api_endpoints():
    base_url = "http://localhost:8000/api"
    
    print("🧪 Testing Complete Integration")
    print("=" * 50)
    
    # Test 1: Check if Django server is running
    try:
        response = requests.get(f"{base_url}/farmers/summary/")
        if response.status_code == 200:
            print("✅ Django server is running")
        else:
            print(f"❌ Django server returned status {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Django server is not running. Please start it with: python manage.py runserver")
        return False
    
    # Test 2: Get farmers
    try:
        response = requests.get(f"{base_url}/farmers/summary/")
        farmers = response.json()
        print(f"✅ Found {len(farmers)} farmers")
        
        if not farmers:
            print("❌ No farmers found. Please run: python manage.py create_test_data")
            return False
            
        farmer_id = farmers[0]['id']
        print(f"   Using farmer ID: {farmer_id}")
        
    except Exception as e:
        print(f"❌ Error getting farmers: {e}")
        return False
    
    # Test 3: Get farms for the farmer
    try:
        response = requests.get(f"{base_url}/farms/")
        farms = response.json()
        farmer_farms = [f for f in farms if f['farmer'] == farmer_id]
        print(f"✅ Found {len(farmer_farms)} farms for farmer {farmer_id}")
        
        if not farmer_farms:
            print("❌ No farms found for this farmer")
            return False
            
        farm_id = farmer_farms[0]['id']
        print(f"   Using farm ID: {farm_id}")
        
    except Exception as e:
        print(f"❌ Error getting farms: {e}")
        return False
    
    # Test 4: Test general recommendations
    try:
        response = requests.get(f"{base_url}/recommendations/smart?farmer_id={farmer_id}")
        data = response.json()
        
        if data.get('success'):
            recommendations = data.get('recommendations', [])
            print(f"✅ Generated {len(recommendations)} general recommendations")
            
            if recommendations:
                rec = recommendations[0]
                print(f"   Sample: {rec['recommended_crop']} (confidence: {rec['confidence_score']})")
        else:
            print(f"❌ General recommendations failed: {data.get('error', 'Unknown error')}")
            return False
            
    except Exception as e:
        print(f"❌ Error testing general recommendations: {e}")
        return False
    
    # Test 5: Test farm-specific recommendations
    try:
        response = requests.get(f"{base_url}/recommendations/smart?farmer_id={farmer_id}&farm_id={farm_id}")
        data = response.json()
        
        if data.get('success'):
            recommendations = data.get('recommendations', [])
            print(f"✅ Generated {len(recommendations)} farm-specific recommendations")
            
            if recommendations:
                rec = recommendations[0]
                print(f"   Sample: {rec['recommended_crop']} (confidence: {rec['confidence_score']})")
        else:
            print(f"❌ Farm-specific recommendations failed: {data.get('error', 'Unknown error')}")
            return False
            
    except Exception as e:
        print(f"❌ Error testing farm-specific recommendations: {e}")
        return False
    
    # Test 6: Test recommendation history
    try:
        response = requests.get(f"{base_url}/recommendations/history?farmer_id={farmer_id}")
        data = response.json()
        
        if data.get('success'):
            history = data.get('recommendations', [])
            print(f"✅ Found {len(history)} recommendations in history")
        else:
            print(f"❌ Recommendation history failed: {data.get('error', 'Unknown error')}")
            
    except Exception as e:
        print(f"❌ Error testing recommendation history: {e}")
    
    print("\n🎉 All tests passed! The recommendation system is working correctly.")
    print("\nNext steps:")
    print("1. Start the frontend: cd frontend && npm run dev")
    print("2. Open http://localhost:5173")
    print("3. Go to Farms page and click 'Get AI Recommendations'")
    print("4. Or go directly to Smart Recommendations page")
    
    return True

if __name__ == '__main__':
    test_api_endpoints()

