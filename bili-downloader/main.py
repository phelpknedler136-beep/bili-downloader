from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
from fastapi import FastAPI
import os
import subprocess
import urllib.request
import json
import ssl
import imageio_ffmpeg  

app = FastAPI()

# ================= 新增：挂载前端网页 =================
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def read_root():
    return RedirectResponse(url="/static/index.html")
# ==================================================

# ================= 终极直连配置 =================
ssl_context = ssl._create_unverified_context()
proxy_handler = urllib.request.ProxyHandler({})
opener = urllib.request.build_opener(proxy_handler, urllib.request.HTTPSHandler(context=ssl_context))
urllib.request.install_opener(opener)
# ================================================

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    "Referer": "https://www.bilibili.com"
}

def fetch_json(url):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req) as response:
        return json.loads(response.read().decode())

def download_file(url, filename):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req) as response, open(filename, 'wb') as out_file:
        out_file.write(response.read())

@app.get("/download")
def download_bili_video(url: str):
    bvid = url.split('/')[-2] if url.endswith('/') else url.split('/')[-1]
    
    try:
        view_api = f"https://api.bilibili.com/x/web-interface/view?bvid={bvid}"
        data = fetch_json(view_api)['data']
        cid = data['cid']
        title = data['title'].replace(" ", "_").replace("/", "_").replace("\\", "_")

        play_api = f"https://api.bilibili.com/x/player/playurl?bvid={bvid}&cid={cid}&fnval=16"
        play_info = fetch_json(play_api)['data']['dash']
        
        video_url = play_info['video'][0]['baseUrl']
        audio_url = play_info['audio'][0]['baseUrl']

        print(f"\n--- 开始下载: {title} ---")
        
        print("正在下载画面流 (可能需要几秒钟)...")
        download_file(video_url, "v.m4s")
                    
        print("正在下载声音流 (可能需要几秒钟)...")
        download_file(audio_url, "a.m4s")

        print("下载完毕，正在自动调用内置 FFmpeg 合并文件...")
        
        ffmpeg_path = imageio_ffmpeg.get_ffmpeg_exe()
        output_name = f"{title}.mp4"
        
        cmd = f'"{ffmpeg_path}" -i v.m4s -i a.m4s -c copy -y "{output_name}"'
        subprocess.run(cmd, shell=True)
        
        if os.path.exists("v.m4s"): os.remove("v.m4s")
        if os.path.exists("a.m4s"): os.remove("a.m4s")

        print("--- 全部搞定！ ---")
        
        return {
            "status": "下载并合并成功！", 
            "最终文件": output_name,
            "提示": "快去你的 bili-downloader 文件夹里看看吧！"
        }
    except Exception as e:
        return {"error": str(e), "message": "如果这还不行，真的有鬼了。"}