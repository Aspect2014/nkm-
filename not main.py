import requests
from config import HF_API_KEY

URL="https://router.huggingface.co/hf-inference/models/facebook/bart-large-mnli"
HEADERS={"Authorization":f"Bearer {HF_API_KEY}"} 
TOPICS=["sports","technology","business","politics","health","war","gaming"]
while True:
    text=input("headline(or exit):")
    if text.lower()=="exit":
        break
    try:
        res=requests.post(URL,headers=HEADERS,json={"inputs":text,"parameters":{"candidate_labels":TOPICS}}).json()
        res=sorted(res,key=lambda x:x["score"],reverse=True)
        top=res[0]
        
        print(f"\nTopic: {top['label']} ({top['score']*100:.1f}%)")

        print("Top 3:", [f"{r['label']} {r['score']*100:.1f}%" for r in res[:3]], "\n")
    except Exception:
           print("error")