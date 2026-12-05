import requests
requests.post("http://localhost:8000/change-rendering-infos",json={"info":"3"},timeout=1)

#resp=requests.get("http://localhost:8000/video/render_info")
#r=resp.json()
#print(r["info"])

# r = requests.get("https://api.github.com")
# print(r.status_code)
# #print(r.json())