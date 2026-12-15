#!/usr/bin/env python3
"""Повний швидкісний бенчмарк Hy4-flash на :8092 (GPU0+GPU1+GPU2, нова збірка).
Зразок: ~/bin/hy4-test-full-benchmark.py (port 8093). Додано збереження JSON.
Запуск: python3 hy4-3gpu-full-benchmark.py [port] [tag]
"""
import requests, time, json, sys
from datetime import datetime

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8092
TAG = sys.argv[2] if len(sys.argv) > 2 else "hy4-3gpu"
URL = f"http://127.0.0.1:{PORT}/v1/chat/completions"
MODEL = "Hy4-flash NVFP4"

def ask(prompt, max_tokens=100, temperature=0.7):
    payload = {"model": MODEL, "messages": [{"role": "user", "content": prompt}],
               "max_tokens": max_tokens, "temperature": temperature}
    t0 = time.time()
    try:
        r = requests.post(URL, json=payload, timeout=300)
        dt = time.time() - t0
        if r.status_code != 200:
            return {"success": False, "error": f"HTTP {r.status_code}"}
        d = r.json(); u = d.get("usage", {})
        pt = u.get("prompt_tokens", 0); ct = u.get("completion_tokens", 0)
        return {"success": True, "prompt_tokens": pt, "completion_tokens": ct,
                "time": dt, "tok/s": ct/dt if dt else 0,
                "prompt_tok/s": pt/dt if dt else 0}
    except Exception as e:
        return {"success": False, "error": str(e)}

short = [("Привіт, як справи?",50),("Що таке Python?",80),("Напиши вірш про kosmos",100),
         ("Поясни що таке AI",100),("1+1=?",30)]
medium = """Обговорімо архітектуру сучасних мовних моделей. Розкажи про:
1. Трансформерну архітектуру та її принципи
2. Механізм attention та чому він ефективний
3. Різновиди трансформерів (BERT, GPT, T5)
4. Механізм Mixture of Experts (MoE)
5. Спекулятивне декодування (speculative decoding)
6. Квантизація та її вплив на швидкість
""" * 3
long_base = """Трансформер — це архітектура нейронної мережі, INTRODUCED у статті "Attention is All You Need" (2017).
Вони використовують механізм self-attention для обробки послідовностей.
Ключові компоненти: multi-head attention, feed-forward networks, layer normalization, residual connections.
Сучасні LLM використовують thousands of parameters і мільярди токенів для навчання.
"""

def main():
    print(f"БЕНЧМАРК Hy4-flash :{PORT} | {datetime.now():%Y-%m-%d %H:%M:%S}")
    results = []
    for p, n in short:
        r = ask(p, n); print(f"short  {n:>3}t: {r.get('tok/s',0):6.1f} tok/s"); results.append({"category":"short","label":p[:40],**r}); time.sleep(0.5)
    for cat, prompt, n in [("medium",medium,200),("long",long_base*10,150)]:
        r = ask(prompt,n); print(f"{cat} {n:>3}t: {r.get('tok/s',0):6.1f} tok/s"); results.append({"category":cat,"label":cat,**r}); time.sleep(0.5)
    base = "Розкажи історію штучного інтелекту від початку до сучасності."
    for n in (50,150,300):
        r = ask(base,n); print(f"compl {n:>3}t: {r.get('tok/s',0):6.1f} tok/s"); results.append({"category":"completion_len","label":f"{n} tok",**r}); time.sleep(0.5)
    for temp in (0.1,0.7,1.0):
        r = ask("Напиши казку про дракона.",100,temp); print(f"temp {temp}: {r.get('tok/s',0):6.1f} tok/s"); results.append({"category":"temperature","label":f"Temp {temp}",**r}); time.sleep(0.5)
    out = f"/home/antonio/.hermes/cache/scratch/{TAG}_{datetime.now():%Y%m%d_%H%M%S}.json"
    json.dump({"port":PORT,"timestamp":datetime.now().isoformat(),"results":results}, open(out,"w"), indent=2, ensure_ascii=False)
    print("Збережено:", out)
    cats = {}
    for r in results:
        if r.get("success"): cats.setdefault(r["category"],[]).append(r["tok/s"])
    for c,v in cats.items(): print(f"  {c:<16}: {sum(v)/len(v):6.1f} tok/s (n={len(v)})")

if __name__ == "__main__": main()
