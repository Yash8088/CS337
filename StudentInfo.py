import requests
import json

url = "https://student-info-api.netlify.app/.netlify/functions/submit_student_info"

data = {
    "UCID": "yba",
    "first_name": "Yash",
    "last_name": "Amin",
    "github_username": "Yash8088",
    "discord_username": "sxensei",
    "favorite_cartoon": "Phineas & Ferb",
    "favorite_language": "Python",
    "movie_or_game_or_book": "NBA2k",
    "section": "101"
}

try:
    response = requests.post(url, json=data, headers={"Content-Type": "application/json"})
    response.raise_for_status() 
    print("Status:", response.status_code)
    print("Response:", response.text)
except requests.exceptions.RequestException as e:
    print("Error:", e)