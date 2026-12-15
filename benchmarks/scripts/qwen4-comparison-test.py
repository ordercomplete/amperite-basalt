#!/usr/bin/env python3
"""
Комплексне порівняння: Qwen4 на GPU0 (:8089) vs GPU1 (:8094)
- Швидкість: короткі/середні/довгі запити
- Якість: самоаналіз, складна генерація
"""
import requests
import time
import json
from datetime import datetime

PORTS = {
    "gpu0": 8089,  # поточний
    "gpu1": 8094   # тестовий (нова збірка)
}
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

def benchmark_speed():
    """Тест швидкості"""
    print("\n" + "="*100)
    print("ТЕСТ ШВИДКОСТІ")
    print("="*100)
    
    prompts = [
        ("Короткий", "Привіт, як справи?", 50),
        ("Середній", "Поясни що таке штучний інтелект", 150),
        ("Довгий", "Напиши детальну відповідь про архітектуру Transformer", 300),
    ]
    
    results = {}
    for label, prompt, max_tok in prompts:
        print(f"\n{label}: {prompt[:50]}")
        results[label] = {}
        
        for gpu, port in PORTS.items():
            result = make_request(port, prompt, max_tokens=max_tok)
            if result["success"]:
                results[label][gpu] = result["tok/s"]
                print(f"  {gpu.upper()} (:{port}): {result['tok/s']:.1f} tok/s, {result['tokens']} токенів за {result['time']:.2f}s")
            else:
                print(f"  {gpu.upper()}: ПОМИЛКА — {result['error']}")
        
        time.sleep(0.5)
    
    return results

def test_quality():
    """Тест якості"""
    print("\n" + "="*100)
    print("ТЕСТ ЯКОСТІ")
    print("="*100)
    
    tests = [
        {
            "name": "Самоаналіз коду",
            "prompt": """
            Знайди помилки в цьому Python коді:
            ```python
            def find_max(numbers):
                max_val = 0
                for num in numbers:
                    if num > max_val:
                        max_val = num
                return max_val
            ```
            """,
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
    
    results = {}
    for test in tests:
        print(f"\nТЕСТ: {test['name']}")
        results[test['name']] = {}
        
        for gpu, port in PORTS.items():
            result = make_request(port, test['prompt'], max_tokens=test['max_tokens'])
            if result["success"]:
                results[test['name']][gpu] = {
                    "tok/s": result["tok/s"],
                    "tokens": result["tokens"],
                    "preview": result["content"][:200]
                }
                print(f"  {gpu.upper()}: {result['tok/s']:.1f} tok/s, {result['tokens']} токенів")
                print(f"     Початок: {result['content'][:100]}...")
            else:
                print(f"  {gpu.upper()}: ПОМИЛКА — {result['error']}")
        
        time.sleep(0.5)
    
    return results

def main():
    print("="*100)
    print(f"КОМПЛЕКСНЕ ПОРІВНЯННЯ: Qwen4 GPU0 vs GPU1")
    print(f"Час: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*100)
    
    # Тест швидкості
    speed_results = benchmark_speed()
    
    # Тест якості
    quality_results = test_quality()
    
    # Підсумок
    print("\n" + "="*100)
    print("ПІДСУМОК:")
    print("="*100)
    
    print("\nШВИДКІСТЬ:")
    for label, gpu_results in speed_results.items():
        if len(gpu_results) == 2:
            gpu0_speed = gpu_results.get("gpu0", 0)
            gpu1_speed = gpu_results.get("gpu1", 0)
            diff = gpu1_speed - gpu0_speed
            pct = (diff / gpu0_speed * 100) if gpu0_speed > 0 else 0
            print(f"  {label:<15}: GPU0={gpu0_speed:.1f}, GPU1={gpu1_speed:.1f} tok/s ({diff:+.1f}, {pct:+.1f}%)")
    
    print("\nЯКІСТЬ (прев'ю):")
    for test_name, gpu_results in quality_results.items():
        print(f"\n  {test_name}:")
        for gpu, data in gpu_results.items():
            print(f"    {gpu.upper()}: {data['tok/s']:.1f} tok/s, {data['tokens']} токенів")
    
    # Зберегти
    output_file = f"/home/antonio/.hermes/cache/scratch/qwen4_comparison_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(output_file, "w") as f:
        json.dump({
            "speed": speed_results,
            "quality": quality_results,
            "timestamp": datetime.now().isoformat()
        }, f, indent=2, ensure_ascii=False)
    
    print(f"\n✅ Результати збережено: {output_file}")
    print("="*100)

if __name__ == "__main__":
    main()
