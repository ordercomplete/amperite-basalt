#!/usr/bin/env python3
"""
Послідовне порівняння: Qwen4 GPU0 (:8089) vs GPU1 (:8094)
Всі тести на GPU0 → потім всі тести на GPU1 (без перетинання по SSD)
"""
import requests
import time
import json
from datetime import datetime

MODEL = "Qwen4-35B-A3B"

def make_request(port, prompt, max_tokens=100, temperature=0.7):
    """Виконати запит"""
    url = f"http://localhost:{port}/v1/chat/completions"
    payload = {
        "model": MODEL,
        "messages": [{"role": "user", "content": prompt}],
        "max_tokens": max_tokens,
        "temperature": temperature
    }
    
    start = time.time()
    try:
        response = requests.post(url, json=payload, timeout=300)
        elapsed = time.time() - start
        
        if response.status_code == 200:
            data = response.json()
            content = data["choices"][0]["message"]["content"]
            usage = data.get("usage", {})
            return {
                "success": True,
                "content": content,
                "tokens": usage.get("completion_tokens", 0),
                "time": elapsed,
                "tok/s": usage.get("completion_tokens", 0) / elapsed if elapsed > 0 else 0
            }
        else:
            return {"success": False, "error": f"HTTP {response.status_code}"}
    except Exception as e:
        return {"success": False, "error": str(e)}

def run_all_tests(port, gpu_label):
    """Запустити всі тести для одного GPU"""
    print(f"\n{'='*100}")
    print(f"ТЕСТИ НА {gpu_label} (порт {port})")
    print(f"{'='*100}")
    
    results = {"speed": {}, "quality": {}}
    
    # === ШВИДКІСТЬ ===
    print("\n--- ШВИДКІСТЬ ---")
    speed_prompts = [
        ("Короткий", "Привіт, як справи?", 50),
        ("Середній", "Поясни що таке штучний інтелект", 150),
        ("Довгий", "Напиши детальну відповідь про архітектуру Transformer", 300),
    ]
    
    for label, prompt, max_tok in speed_prompts:
        result = make_request(port, prompt, max_tokens=max_tok)
        if result["success"]:
            results["speed"][label] = result["tok/s"]
            print(f"  {label:<15}: {result['tok/s']:.1f} tok/s ({result['tokens']} tok за {result['time']:.2f}s)")
        else:
            print(f"  {label:<15}: ПОМИЛКА — {result['error']}")
        time.sleep(1)  # Пауза між запитами
    
    # === ЯКІСТЬ ===
    print("\n--- ЯКІСТЬ ---")
    quality_tests = [
        {
            "name": "Самоаналіз коду",
            "prompt": """Знайди помилки в цьому Python коді:
```python
def find_max(numbers):
    max_val = 0
    for num in numbers:
        if num > max_val:
            max_val = num
    return max_val
```""",
            "max_tokens": 400
        },
        {
            "name": "Складна генерація",
            "prompt": "Напиши функцію на Python для знаходження найкоротшого шляху в графі (алгоритм Дейкстри) з детальними коментарями.",
            "max_tokens": 600
        },
        {
            "name": "Довга відповідь",
            "prompt": "Поясни різницю між Transformer та RNN архітектурами. Дай детальне пояснення з прикладами.",
            "max_tokens": 800
        },
    ]
    
    for test in quality_tests:
        result = make_request(port, test['prompt'], max_tokens=test['max_tokens'])
        if result["success"]:
            results["quality"][test['name']] = {
                "tok/s": result["tok/s"],
                "tokens": result["tokens"],
                "preview": result["content"][:150]
            }
            print(f"  {test['name']:<25}: {result['tok/s']:.1f} tok/s ({result['tokens']} tok)")
        else:
            print(f"  {test['name']:<25}: ПОМИЛКА — {result['error']}")
        time.sleep(1)
    
    return results

def main():
    print("="*100)
    print(f"ПОСЛІДОВНЕ ПОРІВНЯННЯ: Qwen4 GPU0 vs GPU1")
    print(f"Час: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Примітка: всі тести на GPU0 → потім всі на GPU1 (без перетинання SSD)")
    print("="*100)
    
    # Спочатку всі тести на GPU0
    gpu0_results = run_all_tests(8089, "GPU0")
    
    print("\n" + "="*100)
    print("ОЧІКУВАННЯ 5 СЕКУНД (перемикання на GPU1)...")
    print("="*100)
    time.sleep(5)
    
    # Потім всі тести на GPU1
    gpu1_results = run_all_tests(8094, "GPU1")
    
    # Порівняння
    print("\n" + "="*100)
    print("ПІДСУМОК ПОРІВНЯННЯ")
    print("="*100)
    
    print("\nШВИДКІСТЬ:")
    for label in gpu0_results["speed"]:
        gpu0_speed = gpu0_results["speed"].get(label, 0)
        gpu1_speed = gpu1_results["speed"].get(label, 0)
        diff = gpu1_speed - gpu0_speed
        pct = (diff / gpu0_speed * 100) if gpu0_speed > 0 else 0
        emoji = "✅" if diff > 5 else ("❌" if diff < -5 else "➖")
        print(f"  {label:<15}: GPU0={gpu0_speed:>6.1f}, GPU1={gpu1_speed:>6.1f} tok/s ({diff:>+6.1f}, {pct:>+5.1f}%) {emoji}")
    
    print("\nЯКІСТЬ (швидкість генерації):")
    for test_name in gpu0_results["quality"]:
        gpu0_q = gpu0_results["quality"][test_name]["tok/s"]
        gpu1_q = gpu1_results["quality"][test_name]["tok/s"]
        diff = gpu1_q - gpu0_q
        emoji = "✅" if diff > 5 else ("❌" if diff < -5 else "➖")
        print(f"  {test_name:<25}: GPU0={gpu0_q:>6.1f}, GPU1={gpu1_q:>6.1f} tok/s ({diff:>+6.1f}) {emoji}")
    
    # Зберегти
    output_file = f"/home/antonio/.hermes/cache/scratch/qwen4_sequential_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(output_file, "w") as f:
        json.dump({
            "gpu0": gpu0_results,
            "gpu1": gpu1_results,
            "timestamp": datetime.now().isoformat()
        }, f, indent=2, ensure_ascii=False)
    
    print(f"\n✅ Результати збережено: {output_file}")
    print("="*100)

if __name__ == "__main__":
    main()
