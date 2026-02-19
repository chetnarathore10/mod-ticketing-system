import urllib.request
import urllib.parse
import json

url = "http://localhost:8000/api/v1/auth/login"
data = {
    "username": "rohan@taskboard.com",
    "password": "password@1234"
}

def test_urlencoded():
    print("Testing with application/x-www-form-urlencoded...")
    encoded_data = urllib.parse.urlencode(data).encode('utf-8')
    req = urllib.request.Request(url, data=encoded_data)
    try:
        with urllib.request.urlopen(req) as f:
            print(f"Status: {f.status}")
            print(f"Response: {f.read().decode('utf-8')}")
    except Exception as e:
        print(f"Error: {e}")

def test_multipart():
    print("\nTesting with multipart/form-data...")
    boundary = '----Boundary'
    body = (
        f'--{boundary}\r\n'
        f'Content-Disposition: form-data; name="username"\r\n\r\n'
        f'rohan@taskboard.com\r\n'
        f'--{boundary}\r\n'
        f'Content-Disposition: form-data; name="password"\r\n\r\n'
        f'password@1234\r\n'
        f'--{boundary}--\r\n'
    ).encode('utf-8')
    
    req = urllib.request.Request(url, data=body)
    req.add_header('Content-Type', f'multipart/form-data; boundary={boundary}')
    try:
        with urllib.request.urlopen(req) as f:
            print(f"Status: {f.status}")
            print(f"Response: {f.read().decode('utf-8')}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_urlencoded()
    test_multipart()
