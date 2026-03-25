import requests

s = requests.Session()
s.post('http://127.0.0.1:5000/auth/register', data={'username': 'teststudent1', 'password': 'password123', 'role': 'student'})
s.post('http://127.0.0.1:5000/auth/login', data={'username': 'teststudent1', 'password': 'password123'})
res = s.post('http://127.0.0.1:5000/chatbot/ask', json={'message': 'hello'})
print("Chatbot:", res.status_code, res.text)

# Test upload as admin
s.post('http://127.0.0.1:5000/auth/register', data={'username': 'testadmin1', 'password': 'password123', 'role': 'admin'})
s.post('http://127.0.0.1:5000/auth/login', data={'username': 'testadmin1', 'password': 'password123'})
files = {'file': ('test.pdf', b'dummy content')}
data = {'title': 'Test', 'subject': 'Test'}
res = s.post('http://127.0.0.1:5000/materials/upload', data=data, files=files)
print("Upload:", res.status_code, res.text[:200])

