import requests
import time
import json

def test_api():
    url = "http://localhost:5000/api/detect"
    
    # Test cases targeting the 4 categories
    test_cases = [
        {
            "text": "The quick brown fox jumps over the lazy dog.",
            "desc": "Simpler (Likely AI/Minimal)"
        },
        {
            "text": "In a digital era defined by rapid technological advancement, artificial intelligence has emerged as a cornerstone of modern innovation.",
            "desc": "Generic AI (AI)"
        },
        {
            "text": "I went to the store today. It was raining. I bought some apples.",
            "desc": "Simple Human (Partial/Minimal)"
        },
        {
            "text": "The sheer audacity of the sunset, bleeding crimson into the bruised purple of the horizon, left me utterly breathless and contemplative.",
            "desc": "Complex Creative (Human)"
        }
    ]

    print("Checking backend...")
    for case in test_cases:
        payload = {"text": case["text"]}
        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                data = response.json()
                ppl = data.get('perplexity', 'N/A')
                cat = data.get('label', 'N/A')
                print(f"[{case['desc']}] PPL: {ppl} -> {cat}")
            else:
                print(f"Error {response.status_code}: {case['desc']}")
        except Exception as e:
            print(f"Request failed: {e}")

if __name__ == "__main__":
    test_api()
