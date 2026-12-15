#!/usr/bin/env python3
"""
Повний бенчмарк Hy4-flash TEST (:8093, Нова збірка DFly2)
Різні режими: короткі/середні/довгі запити, різний контекст
"""
import requests
import time
import json
import sys
from datetime import datetime

PORT = 8093
URL = f"http://localhost:{PORT}/v1/chat/completions"
MODEL = "Hy4-flash NVFP4"

def make_request(prompt, max_tokens=100, temperature=0.7):
    """Виконати запит і повернути метрики"""
    payload = {
        "model": MODEL,
        "messages": [{"role": "user", "content": prompt}],
        "max_tokens": max_tokens,
        "temperature": temperature
    }
    
    start = time.time()
    try:
        response = requests.post(URL, json=payload, timeout=300)
        elapsed = time.time() - start
        
        if response.status_code == 200:
            data = response.json()
            usage = data.get("usage", {})
            prompt_tokens = usage.get("prompt_tokens", 0)
            completion_tokens = usage.get("completion_tokens", 0)
            
            # Витягнути інформацію про drafts з logs (якщо є)
            return {
                "prompt_tokens": prompt_tokens,
                "completion_tokens": completion_tokens,
                "time": elapsed,
                "tok/s": completion_tokens / elapsed if elapsed > 0 else 0,
                "prompt_tok/s": prompt_tokens / elapsed if elapsed > 0 else 0,
                "success": True
            }
        else:
            return {"success": False, "error": f"HTTP {response.status_code}"}
    except Exception as e:
        return {"success": False, "error": str(e)}

def print_result(label, result):
    """Вивести результат у зручному форматі"""
    if result["success"]:
        print(f"{label:<50} | prompt: {result['prompt_tokens']:>6} tok | "
              f"completion: {result['completion_tokens']:>4} tok | "
              f"time: {result['time']:>6.2f}s | "
              f"speed: {result['tok/s']:>6.1f} tok/s | "
              f"prefill: {result['prompt_tok/s']:>6.1f} tok/s")
    else:
        print(f"{label:<50} | ПОМИЛКА: {result['error']}")

def main():
    print("="*120)
    print(f"БЕНЧМАРК Hy4-flash TEST (порт {PORT}, Нова збірка DFly2)")
    print(f"Час: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*120)
    
    results = []
    
    # === ТЕСТИ 1: КОРОТКІ ЗАПИТИ (маленький контекст) ===
    print("\n📝 ТЕСТИ 1: КОРОТКІ ЗАПИТИ (контекст ~30-100 токенів)")
    print("-"*120)
    
    short_prompts = [
        ("Привіт, як справи?", 50),
        ("Що таке Python?", 80),
        ("Напиши вірш про kosmos", 100),
        ("Поясни що таке AI", 100),
        ("1+1=?", 30),
    ]
    
    for prompt, max_tok in short_prompts:
        label = f"Короткий ({max_tok} tok): {prompt[:40]}"
        result = make_request(prompt, max_tokens=max_tok)
        print_result(label, result)
        results.append({"category": "short", "label": label, **result})
        time.sleep(0.5)
    
    # === ТЕСТИ 2: СЕРЕДНІ ЗАПИТИ (контекст ~500-2000 токенів) ===
    print("\n📝 ТЕСТИ 2: СЕРЕДНІ ЗАПИТИ (контекст ~500-2000 токенів)")
    print("-"*120)
    
    medium_prompt = """
    Обговорімо архітектуру сучасних мовних моделей. Розкажи про:
    1. Трансформерну архітектуру та її принципи
    2. Механізм attention та чому він ефективний
    3. Різновиди трансформерів (BERT, GPT, T5)
    4. Механізм Mixture of Experts (MoE)
    5. Спекулятивне декодування (speculative decoding)
    6. Квантизація та її вплив на швидкість
    """ * 3  # ~1500 токенів
    
    result = make_request(medium_prompt, max_tokens=200)
    print_result("Середній (~1500 tok prompt, 200 completion)", result)
    results.append({"category": "medium", "label": "Середній контекст", **result})
    time.sleep(0.5)
    
    # === ТЕСТИ 3: ДОВГІ ЗАПИТИ (контекст ~5000-10000 токенів) ===
    print("\n📝 ТЕСТИ 3: ДОВГІ ЗАПИТИ (контекст ~5000-10000 токенів)")
    print("-"*120)
    
    # Створити довгий промпт повторенням
    long_base = """
    Трансформер — це архітектура нейронної мережі, INTRODUCED у статті "Attention is All You Need" (2017).
    Вони використовують механізм self-attention для обробки послідовностей.
    Ключові компоненти: multi-head attention, feed-forward networks, layer normalization, residual connections.
    Сучасні LLM використовують thousands of parameters і мільярди токенів для навчання.
    """
    long_prompt = long_base * 10  # ~5000 токенів
    
    result = make_request(long_prompt, max_tokens=150)
    print_result("Довгий (~5000 tok prompt, 150 completion)", result)
    results.append({"category": "long", "label": "Довгий контекст", **result})
    time.sleep(0.5)
    
    # === ТЕСТИ 4: РІЗНА ДОВЖИНА COMPLETION ===
    print("\n📝 ТЕСТИ 4: РІЗНА ДОВЖИНА ВІДПОВІДІ (short/medium/long completion)")
    print("-"*120)
    
    base_prompt = "Розкажи історію штучного інтелекту від початку до сучасності."
    
    for max_tok, label in [(50, "Short completion (50 tok)"), 
                           (150, "Medium completion (150 tok)"),
                           (300, "Long completion (300 tok)")]:
        result = make_request(base_prompt, max_tokens=max_tok)
        print_result(label, result)
        results.append({"category": "completion_len", "label": label, **result})
        time.sleep(0.5)
    
    # === ТЕСТИ 5: ТЕМПЕРАТУРА ===
    print("\n📝 ТЕСТИ 5: ВПЛИВ ТЕМПЕРАТУРИ (0.1 vs 0.7 vs 1.0)")
    print("-"*120)
    
    for temp in [0.1, 0.7, 1.0]:
        result = make_request("Напиши казку про дракона.", max_tokens=100, temperature=temp)
        print_result(f"Temperature {temp}", result)
        results.append({"category": "temperature", "label": f"Temp {temp}", **result})
        time.sleep(0.5)
    
    # === ПІДСУМОК ===
    print("\n" + "="*120)
    print("ПІДСУМОК:")
    print("="*120)
    
    categories = {}
    for r in results:
        cat = r.get("category", "unknown")
        if cat not in categories:
            categories[cat] = []
        if r["success"]:
            categories[cat].append(r["tok/s"])
    
    for cat, speeds in categories.items():
        if speeds:
            avg = sum(speeds) / len(speeds)
            print(f"  {cat:<20}: {avg:>6.1f} tok/s (середнє з {len(speeds)} запитів)")
    
    # Зберегти повні результати
    output_file = f"/home/antonio/.hermes/cache/scratch/benchmark_full_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(output_file, "w") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    
    print(f"\n✅ Повні результати збережено: {output_file}")
    print("="*120)

if __name__ == "__main__":
    main()
