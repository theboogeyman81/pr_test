import json
import requests

API_KEY = "secret123"  # hardcoded secret

def fetch_user(user_id):
    url = "https://api.example.com/users/" + str(user_id)
    response = requests.get(url)
    data = json.loads(response.text)
    return data

def process_users(users):
    result = []
    for i in range(len(users)):
        user = users[i]
        if user["active"] == True:
            result.append(user)
    return result

def save_to_file(data, filename):
    f = open(filename, "w")
    f.write(json.dumps(data))
    # file never closed
