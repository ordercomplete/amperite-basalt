#!/usr/bin/env python3
"""
Повний бенчмарк Amperite з фіксацією піків decode/prefill.
Вимірює на різних довжинах запитів таGenerations.
"""

import argparse
import json
import time
import subprocess
import sys
from datetime import datetime
from pathlib import Path

def query_model(port, prompt, max_tokens=100, timeout=60):
    """Відправити запит до моделі і повернути результаат."""
    import urllib.request
    
    url = f"http://localhost:{port}/v1/chat/completions"
    data = json.dumps({
        "model": "default",
        "messages": [{"role": "user", "content": prompt}],
        "max_tokens": max_tokens,
        "temperature": 0.7,
        "stream": False
    }).encode('utf-8')
    
    req = urllib.request.Request(url, data=data, headers={'Content-Type': 'application/json'})
    
    try:
        start = time.time()
        with urllib.request.urlopen(req, timeout=timeout) as response:
            result = json.loads(response.read().decode('utf-8'))
            elapsed = time.time() - start
            
            usage = result.get('usage', {})
            prompt_tokens = usage.get('prompt_tokens', len(prompt) // 4)
            completion_tokens = usage.get('completion_tokens', max_tokens)
            
            decode_speed = completion_tokens / elapsed if elapsed > 0 else 0
            prefill_speed = prompt_tokens / elapsed if elapsed > 0 else 0
            
            return {
                'success': True,
                'prompt_tokens': prompt_tokens,
                'completion_tokens': completion_tokens,
                'time': elapsed,
                'decode_tok_s': decode_speed,
                'prefill_tok_s': prefill_speed,
                'content': result.get('choices', [{}])[0].get('message', {}).get('content', '')[:200]
            }
    except Exception as e:
        return {'success': False, 'error': str(e)}

def run_benchmark(port, model_name, gpus, output_file):
    """Запустити повний бенчмарк."""
    
    print(f"🔧 Бенчмарк: {model_name} на {gpus} GPU (порт :{port})")
    print(f"📅 Час: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)
    
    results = {
        'timestamp': datetime.now().isoformat(),
        'model': model_name,
        'gpus': gpus,
        'port': port,
        'tests': []
    }
    
    # Тестові запити різної довжини
    test_cases = [
        # Short prompts
        {'category': 'short', 'prompt': 'Привіт, як справи?', 'max_tokens': 50},
        {'category': 'short', 'prompt': 'Що таке Python?', 'max_tokens': 80},
        {'category': 'short', 'prompt': '1+1=?', 'max_tokens': 30},
        
        # Medium prompts
        {'category': 'medium', 'prompt': 'Поясни детальну різницю між список comprehensions та map() в Python з прикладами.', 'max_tokens': 200},
        {'category': 'medium', 'prompt': 'Напиши функцію для сортування списку словників за полем.', 'max_tokens': 300},
        
        # Long prompts
        {'category': 'long', 'prompt': 'Проаналізуй наведений код і знайди всі можливі помилки:\n' + 'def example():\n    x = [1, 2, 3]\n    return x.reverse()\n' * 50, 'max_tokens': 500},
        
        # Long generations
        {'category': 'long_gen', 'prompt': 'Напиши детальну статтю про Transformer архітектуру (мінімум 1000 слів).', 'max_tokens': 1500},
        {'category': 'long_gen', 'prompt': 'Створи повний Python модуль для роботи з файлами з обробкою помилок.', 'max_tokens': 1200},
        
        # Mixed workloads (реалістичні задачі)
        {'category': 'mixed', 'prompt': 'Створи CSV файл з даними про товари: назва, ціна, кількість. Додай 20 рядків.', 'max_tokens': 800},
        {'category': 'mixed', 'prompt': 'Напиши скрипт для аналізу лог-файлів: підрахунок помилок, середній час відповіді.', 'max_tokens': 1000},
    ]
    
    peak_decode = 0
    peak_prefill = 0
    all_decode = []
    all_prefill = []
    
    for i, test in enumerate(test_cases, 1):
        print(f"\n[{i}/{len(test_cases)}] {test['category']}: {test['prompt'][:50]}...")
        
        result = query_model(port, test['prompt'], test['max_tokens'])
        
        if result['success']:
            print(f"  ✅ Decode: {result['decode_tok_s']:.1f} t/s | Prefill: {result['prefill_tok_s']:.1f} t/s")
            print(f"  tokens: {result['prompt_tokens']} prompt + {result['completion_tokens']} completion = {result['time']:.2f}s")
            
            # Оновити піки
            peak_decode = max(peak_decode, result['decode_tok_s'])
            peak_prefill = max(peak_prefill, result['prefill_tok_s'])
            all_decode.append(result['decode_tok_s'])
            all_prefill.append(result['prefill_tok_s'])
            
            results['tests'].append({
                'category': test['category'],
                'prompt_preview': test['prompt'][:100],
                'success': True,
                'prompt_tokens': result.get('prompt_tokens', 0),
                'completion_tokens': result.get('completion_tokens', 0),
                'time': result.get('time', 0),
                'decode_tok_s': result.get('decode_tok_s', 0),
                'prefill_tok_s': result.get('prefill_tok_s', 0),
            })
        else:
            print(f"  ❌ Помилка: {result['error']}")
            results['tests'].append({
                'category': test['category'],
                'prompt_preview': test['prompt'][:100],
                'success': False,
                'error': result.get('error', 'unknown'),
            })
        
        time.sleep(1)  # Пауза між запитами
    
    # Підсумок
    print("\n" + "=" * 60)
    print("📊 ПІДСУМОК:")
    print(f"  Peak Decode:  {peak_decode:.1f} t/s")
    print(f"  Peak Prefill: {peak_prefill:.1f} t/s")
    print(f"  Avg Decode:   {sum(all_decode)/len(all_decode):.1f} t/s")
    print(f"  Avg Prefill:  {sum(all_prefill)/len(all_prefill):.1f} t/s")
    print(f"  Тестів:       {len(results['tests'])}")
    
    results['summary'] = {
        'peak_decode': peak_decode,
        'peak_prefill': peak_prefill,
        'avg_decode': sum(all_decode)/len(all_decode),
        'avg_prefill': sum(all_prefill)/len(all_prefill),
        'total_tests': len(results['tests']),
        'successful': sum(1 for t in results['tests'] if t.get('success')),
    }
    
    # Зберегти
    output_path = Path(output_file)
    output_path.parent.mkdir(exist_ok=True)
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    
    print(f"\n💾 Збережено: {output_path}")
    return results

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Повний бенчмарк Amperite')
    parser.add_argument('--port', type=int, default=8092, help='Порт моделі')
    parser.add_argument('--model', type=str, default='hy4-flash', help='Назва моделі')
    parser.add_argument('--gpus', type=int, default=3, help='Кількість GPU')
    parser.add_argument('--output', type=str, default=None, help='Файл виводу')
    
    args = parser.parse_args()
    
    if args.output is None:
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        args.output = f"benchmarks/results/full_{args.model}_{timestamp}.json"
    
    run_benchmark(args.port, args.model, args.gpus, args.output)