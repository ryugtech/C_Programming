import os
import subprocess
import http.server
import socketserver
import webbrowser
import threading
import time

PORT = 8000

# Cygwin DLL(cygwin1.dll)을 찾을 수 있도록 환경 변수 PATH에 추가
env = os.environ.copy()
env["PATH"] = r"C:\cygwin\bin;" + env.get("PATH", "")

# 1. geo2.exe 실행하여 gpsdata.csv -> output.json 변환
print("1. geo2.exe로 좌표 데이터를 변환하는 중...")
with open("gpsdata.csv", "r", encoding="utf-8") as infile, \
     open("output.json", "w", encoding="utf-8") as outfile:
    subprocess.run(["geo2.exe"], stdin=infile, stdout=outfile, env=env, check=True)
print("   -> output.json 생성 완료!")

# 2. 서버가 켜진 직후 브라우저 자동 실행
def open_browser():
    time.sleep(1)
    webbrowser.open(f"http://localhost:{PORT}/map.html")

threading.Thread(target=open_browser, daemon=True).start()

# 3. 파이썬 로컬 웹 서버 실행
Handler = http.server.SimpleHTTPRequestHandler
with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print(f"2. 웹 서버 실행 중: http://localhost:{PORT}/map.html")
    print("   (종료하려면 터미널을 클릭하고 Ctrl + C 를 누르세요)")
    httpd.serve_forever()