from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import base64
import mimetypes
from fastapi.responses import FileResponse
import subprocess
import sys
from pathlib import Path
import derivative_values
import json
import general_derivatives as gd
#uvicorn main:app --reload
#uvicorn main:app --host 0.0.0.0 --port 8000
#cloudflared tunnel --url http://localhost:8000
#uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4 --no-access-log --reload 
app = FastAPI()
# Allow your Vercel frontend to call this API
#kein slash hinten an origins
render_progress="nix"
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "https://manim-ochre.vercel.app",
        "*",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def read_root():
    return {"message": "FastAPI backend is running"}


@app.get("/picture/{filename}")
async def get_picture(filename: str):
    # Adjust path to your video folder
    #/home/julius/Desktop/manim-main/derivatives-app/backend/2x7
    real_filename=""
    for f in filename:
        if f=="|":
            real_filename+="/"
        else:
            real_filename+=f

    path = f"/home/julius/Desktop/manim-backend/derivatives-app/backend/video/{real_filename}/images/derivatives_simple/ function.png"
    #derivatives-app/backend/video/2x2/images/derivatives_simple/Derivatives_ManimCE_v0.22.0.png
    print(real_filename)
    mime_type, _ = mimetypes.guess_type(path)
    return FileResponse(
        path,
        media_type=mime_type or "video/mp4",
        headers={"Accept-Ranges": "bytes"},
    )



@app.post("/send-text")
async def receive_text(data: dict):
    
    user_text = data.get("text")
    user_min=data.get("min")
    user_max=data.get("max")
    print(user_text)
    if gd.check_input(user_text):
        finished=await render_picture(user_text,user_min,user_max)
        accepted=True
    else:
        accepted=False
    
    return {"received": user_text, "length": len(user_text),"accepted":accepted}


async def render_picture(text,min,max):
    subprocess.run(
        [
            sys.executable,
            "-m",
            "manim",
           "--media_dir","./video/"+str(text) ,
            "-qh",
            "-o function",
            str("derivatives_simple.py"),
            "Derivatives",
        ],
        input=f"{text}\n{min}\n{max}\n",
        text=True,
        check=True,
    )
    return "Dings"


@app.post("/send-text-video")
async def receive_text_video(data: dict):
    
    user_text = data.get("text")
    user_min=data.get("min")
    user_max=data.get("max")
    if gd.check_input(user_text):
        await change_json_value("0/12",user_text)
        print(user_text)
        finished=await render_video(user_text,user_min,user_max)
        accepted=True
    else:
        accepted=False
    return {"received": user_text, "length": len(user_text),"accepted":accepted}
    

async def render_video(text,min,max):
    subprocess.run(
        [
            sys.executable,
            "-m",
            "manim",
           "--media_dir","./video/"+str(text) ,
            "-qh",
            str("useful_derivatives.py"), 
            "Derivatives",
        ],
        input=f"{text}\n{min}\n{max}\n",
        text=True,
        check=True,
    )
    return "Dings"
#/home/julius/Desktop/manim-main/derivatives-app/backend/video/8x7+2/videos/useful_derivatives/1080p60/Derivatives.mp4
#/home/julius/Desktop/manim-backend/derivatives-app/backend/video/8x7+2/videos/useful_derivatives/1080p60/Derivatives.mp4' 
@app.get("/video/{filename}")
async def get_video(filename: str):
    # Adjust path to your video folder
    #/home/julius/Desktop/manim-main/derivatives-app/backend/2x7
    real_filename=""
    for f in filename:
        if f=="|":
            real_filename+="/"
        else:
            real_filename+=f
    path = f"/home/julius/Desktop/manim-backend/derivatives-app/backend/video/{real_filename}/videos/useful_derivatives/1080p60/Derivatives.mp4"
    #derivatives-app/backend/video/2x2/images/derivatives_simple/Derivatives_ManimCE_v0.22.0.png
    await add_to_database()
    mime_type, _ = mimetypes.guess_type(path)
    return FileResponse(
        path,
        media_type=mime_type or "video/mp4",
        headers={"Accept-Ranges": "bytes"},
    )


@app.get("/values/{filename}")
async def get_values(filename: str):
    # Adjust path to your video folder
    #/home/julius/Desktop/manim-main/derivatives-app/backend/2x7
    path = f"/home/julius/Desktop/manim-backend/derivatives-app/backend/video/{filename}/images/derivatives_simple/Derivatives_ManimCE_v0.22.0.png"
    #derivatives-app/backend/video/2x2/images/derivatives_simple/Derivatives_ManimCE_v0.22.0.png
    
    mime_type, _ = mimetypes.guess_type(path)
    return FileResponse(
        path,
        media_type=mime_type or "video/mp4",
        headers={"Accept-Ranges": "bytes"},
    )



@app.post("/send-text-values")
async def receive_text(data: dict):
    
    user_text = data.get("text")
    print(user_text)
    values=await get_values(user_text)
    return values

@app.post("/change-rendering-infos")
async def give_render_value(data:dict):
    
    info=data["info"]
    pos=data["function"]
    print()
    print("in")
    print(pos)
    print(info)
    await change_json_value(info,pos)
    # with open("rendering_infos.json", "r", encoding="utf-8") as f:
    #     data = json.load(f)          # file -> dict
    # data["info"] = info             # change or add a value
    # #del data["old_key"]              # remove a key
    # with open("rendering_infos.json", "w", encoding="utf-8") as f:
    #     json.dump(data, f, indent=4)  # dict -> file
    # return True
    
@app.post("/video_render_info/")
async def send_render_info(user_data:dict):
    print()
        
    print("out:")
    try:
        function=user_data.get("out_text")
        with open("/home/julius/Desktop/manim-backend/derivatives-app/backend/rendering_infos.json", "r", encoding="utf-8") as f:
            data = json.load(f) 
        with open("/home/julius/Desktop/manim-backend/derivatives-app/backend/average_time.json", "r", encoding="utf-8") as f:
            average_data = json.load(f) 
        
        output=data[function]
        print(output)
        val=0
        if output[1]=="/":
            val=int(output[0])
        else:
            val=int(output[0:2])
        
        
        if val==12 or val==11:
            avg_time=5
        else:
            avg_time=average_data[1][val] #1 means max values, 0 means avg. values
        
        print(avg_time)
        
        
        print(function)
        return {"info": str(output),"time":str(avg_time)}
    except:
        print("nooo")
        return {"info": "0","time":"0"}

async def change_json_value(val:str,pos:str):
    with open("rendering_infos.json", "r", encoding="utf-8") as f:
        data = json.load(f)          # file -> dict
    data[pos] = val            # change or add a value
    #del data["old_key"]              # remove a key
    with open("rendering_infos.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)  # dict -> file
    return True

@app.post("/change-time-infos")
async def give_time_value(data:dict):
    render=data["render"]
    time=data["time"]
    start=data["start"]
    render+=start
    print()
    print("in2")
    print(render)
    print(time)
    await change_time_value(time,render)

async def change_time_value(val:str,pos:str):
    with open("time_infos.json", "r", encoding="utf-8") as f:
        data = json.load(f)          # file -> dict
    data[pos] = val        # change or add a value
    print(pos[len(pos)-1])
    print(pos[0:len(pos)-1])
    if pos[len(pos)-1]=="e":
        data[pos[0:len(pos)-1]]=data[pos]-data[pos[0:len(pos)-1]+"s"]
    #del data["old_key"]              # remove a key
    with open("time_infos.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)  # dict -> file
    return True

async def add_to_database():
    result=[]
    overall_time=0
    with open("time_infos.json", "r", encoding="utf-8") as f:
        data = json.load(f)    
    for i in range(1,13):
        if str(i) in data:
            overall_time+=data[str(i)]
            result.append(data[str(i)])
        else:
            print("incomplete list")
            return True
    result.append(overall_time)
    with open("time_data.json", "r", encoding="utf-8") as f:
        return_data = json.load(f)          # file -> dict
    return_data.append(result)
    if len(return_data)<200:
        await make_average(return_data)
    with open("time_data.json", "w", encoding="utf-8") as f:
        json.dump(return_data, f, indent=4)  # dict -> file
    return True

async def make_average(data):
    total_output=[]
    output=[]
    output2=[]
    for i in range(0,12):
        current_total:float=0
        subtracted=0
        maximum=0
        for d in data:
            if d[i]<1.5 or(i==11 and d[i]<30):
                subtracted+=1
                continue
            current_total+=d[i]
            if d[i]>maximum:
                maximum=d[i]
        average=current_total/float(len(data)-subtracted)
        output.append(average)
        output2.append(maximum)
    total_output.append(output)
    total_output.append(output2)
    print(output)
    with open("average_time.json", "w", encoding="utf-8") as f:
        json.dump(total_output, f, indent=4)  # dict -> file

# "1": 5.911879301071167,
# "2": 3.77992582321167,
# "3": 7.113218784332275,
# "4": 3.7570130825042725,
# "5": 7.300840616226196,
# "6": 4.172029972076416,
# "7": 8.974829196929932,
# "9": 7.70251989364624,
# "10": 9.446556329727173,
# "11": 4.315266847610474,
# "12": 9.85194444656372

# "1": 5.960581302642822,
# "2": 4.026048421859741,
# "3": 6.914341926574707,
# "4": 4.143171787261963,
# "5": 7.886761426925659,
# "6": 4.362929105758667,
# "7": 9.162120819091797,
# "9": 7.576658487319946,
# "10": 9.434610366821289,
# "11": 4.097946882247925,
# "12": 10.352030277252197

# "1": 8.368755102157593,
# "2": 5.260202884674072,
# "3": 8.702301740646362,
# "4": 3.8410439491271973,
# "5": 10.602900981903076,
# "6": 4.282012462615967,
# "7": 11.864303350448608,
# "9": 8.867712259292603,
# "10": 12.534401416778564,
# "11": 4.45425820350647,
# "12": 12.261157989501953