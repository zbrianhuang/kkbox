import requests

import os
from dotenv import load_dotenv
from db import DynamoDBHandler


load_dotenv()



def get_token():
    url = "https://account.kkbox.com/oauth2/token"

    headers = {
        "Content-Type": "application/x-www-form-urlencoded"
    }

    payload = {
        "grant_type": "client_credentials",
        "client_id": os.getenv("ID"),
        "client_secret": os.getenv("SECRET")
    }

    response = requests.post(url, headers=headers, data=payload)

    if response.status_code == 200:
        token_data = response.json()
        print(token_data)
    else:
        print(f"Error {response.status_code}: {response.text}")
    return token_data['access_token']

def search_artist(token: str , query: str):
    url = "https://api.kkbox.com/v1.1/search"

    headers = {
        "Authorization": f"Bearer {token}",
        "accept": "application/json"
    }

    params = {
        "q": query,
        "type": "artist,track",
        "territory": "TW"
    }

    response = requests.get(url, headers=headers, params=params)

    # print n out
    n = 0
    artists = response.json()['artists']
    for i in range(n):
        print((artists['data'][i]['name'],artists['data'][i]['id']))

    if response.status_code == 200:
        return (artists['data'][0]['name'],artists['data'][0]['id'])
    else:
        print(f"Search Error {response.status_code}: {response.text}")
        return None
def get_top_songs(token, artist_id) -> [(str,str)]:
    url = f"https://api.kkbox.com/v1.1/artists/{artist_id}/top-tracks"
    output = []

    headers = {
        "Authorization": f"Bearer {token}",
        "accept": "application/json"
    }

    params = {
        "territory": "TW",
        "limit": 20
    }

    response = requests.get(url, headers=headers, params=params)

    if response.status_code == 200:
        song_lst = response.json()['data']
        for song in song_lst:
            output.append((song['id'],song['name']))
        return output
    else:
        print(f"Error fetching top tracks: {response.status_code}")
        return None


def put(artist_id, artist_name, top_songs):
    db = DynamoDBHandler()
    db.save_artist_top_songs(artist_id, artist_name, top_songs)


access_token = get_token()

(name, artist_id)= search_artist(access_token, "jay chou")


top_songs = get_top_songs(access_token, artist_id)

if artist_id and top_songs:
    put(artist_id, name, top_songs)



#https://widget.kkbox.com/v1/?id=OraVq5QVf78HW_IAHz&type=song&terr=tw
