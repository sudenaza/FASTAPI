PyCharm'da kod dosyasına yazdıklarım : 

from fastapi import FastAPI

sudenaz = FastAPI()
@sudenaz.get("/")
def hello_world():
    return "Hello World!"

Terminale yazdıklarım:

pip install fastapi uvicorn 
python masraff.py
uvicorn masraff:sudenaz --reload

oluşan çıktı: http://127.0.0.1:8000
