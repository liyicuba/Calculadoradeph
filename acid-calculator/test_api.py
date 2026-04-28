import requests
import json

# Test the API endpoints
base_url = 'http://localhost:5000'

def test_calculate_ph():
    print("Testing /calculate-ph endpoint...")
    
    test_data = {
        "concentration": 0.1,
        "ka": 1.8e-5
    }
    
    response = requests.post(f'{base_url}/calculate-ph', 
                          json=test_data,
                          headers={'Content-Type': 'application/json'})
    
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}")

def test_calculate_proportions():
    print("\nTesting /calculate-proportions endpoint...")
    
    test_data = {
        "concentration": 0.1,
        "ka": 1.8e-5,
        "ph": 4.75
    }
    
    response = requests.post(f'{base_url}/calculate-proportions', 
                          json=test_data,
                          headers={'Content-Type': 'application/json'})
    
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}")

if __name__ == '__main__':
    try:
        test_calculate_ph()
        test_calculate_proportions()
    except Exception as e:
        print(f"Error running tests: {e}")
        print("Make sure the Flask server is running on port 5000")