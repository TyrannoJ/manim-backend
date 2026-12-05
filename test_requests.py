import requests
r=requests.post("http://localhost:8000/change-rendering-infos/",json={"info":"3"},timeout=1)
#r.raise_for_status()          # raises on 4xx/5xx
#print("Arrived and accepted:", r.status_code)
resp=requests.get("http://localhost:8000/video_render_info")
r=resp.json()
print(r["info"])

# r = requests.get("https://api.github.com")
# print(r.status_code)
#print(r.json())