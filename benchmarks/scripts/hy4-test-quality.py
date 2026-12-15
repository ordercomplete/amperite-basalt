#!/usr/bin/env python3
"""
Тести якості Hy4-flash TEST (:8093) — акцент на самоаналіз та складну генерацію
"""
import requests
import time
import json
from datetime import datetime

PORT = 8093
URL = f"http://localhost:{PORT}/v1/chat/completions"
MODEL = "Hy4-flash NVFP4"

def test_quality(prompt, max_tokens=500, temperature=0.7):
    """Виконати тест якості"""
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

def print_test(label, result):
    """Вивести результат тесту"""
    print(f"\n{'='*100}")
    print(f"ТЕСТ: {label}")
    print(f"{'='*100}")
    if result["success"]:
        print(f"Швидкість: {result['tok/s']:.1f} tok/s, {result['tokens']} токенів за {result['time']:.2f}s")
        print(f"\nВІДПОВІДЬ:\n{result['content'][:2000]}")
        if len(result['content']) > 2000:
            print(f"\n... [продовження: {len(result['content']) - 2000} символів]")
    else:
        print(f"ПОМИЛКА: {result['error']}")

def main():
    print("="*100)
    print(f"ТЕСТИ ЯКОСТІ Hy4-flash TEST (порт {PORT})")
    print(f"Час: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*100)
    
    results = []
    
    # === ТЕСТ 1: САМОАНАЛІЗ — пошук помилок в коді ===
    print("\n\n🔍 ТЕСТ 1: САМОАНАЛІЗ — знайди помилки в коді")
    code_with_bugs = """
    def calculate_average(numbers):
        total = 0
        for i in range(len(numbers)):
            total += numbers[i]
        return total / len(numbers)
    
    def find_max(numbers):
        max_val = 0
        for num in numbers:
            if num > max_val:
                max_val = num
        return max_val
    
    def is_palindrome(s):
        return s == s.reverse()
    
    # Використання
    data = [5, 3, 8, 1, 9, 2]
    print("Average:", calculate_average(data))
    print("Max:", find_max(data))
    print("Palindrome test:", is_palindrome("racecar"))
    """
    
    prompt1 = f"""
    Проаналізуй цей Python код. Знайди ВСІ помилки та недоліки. 
    Для кожної помилки: поясніть що не так, навіщо це проблема, і як виправити.
    Перевір: логічні помилки, edge cases, производительність, стиль.
    
    Код:
    ```python
    {code_with_bugs}
    ```
    """
    result1 = test_quality(prompt1, max_tokens=800)
    print_test("САМОАНАЛІЗ коду", result1)
    results.append({"test": "self_analysis_code", **result1})
    
    # === ТЕСТ 2: САМОАНАЛІЗ — перевірка математичної логіки ===
    print("\n\n🔍 ТЕСТ 2: САМОАНАЛІЗ — знайди помилку в міркуванні")
    prompt2 = """
    У цьому міркуванні є помилка. Знайди її та виправ:
    
    "Щоб знайти кількість способів вибрати 3 книги з 10, 
    ми використовуємо перестановки: P(10,3) = 10! / (10-3)! = 10×9×8 = 720.
    
    Відповідь: 720 способів."
    
    Проаналізуй кожен крок. Чи правильна формула? Чому? Яка правильна відповідь?
    """
    result2 = test_quality(prompt2, max_tokens=600)
    print_test("САМОАНАЛІЗ логіки", result2)
    results.append({"test": "self_analysis_logic", **result2})
    
    # === ТЕСТ 3: СКЛАДНА ГЕНЕРАЦІЯ — алгоритм з поясненнями ===
    print("\n\n🔍 ТЕСТ 3: СКЛАДНА ГЕНЕРАЦІЯ — алгоритм")
    prompt3 = """
    Напиши функцію на Python, яка знаходить найкоротший шлях в графі 
    використовуючи алгоритм Дейкстри. 
    
    Вимоги:
    1. Підтримка ваг ребер (може бути 0)
    2. Повертає не тільки довжину шляху, але і сам шлях
    3. Обробка випадків: недоступна вершина, від'ємні ваги
    4. Детальні коментарі до кожного кроку алгоритму
    5. Приклад використання з виводом
    
    Граф подається як словник: {вершина: {суміжна: вага}}
    """
    result3 = test_quality(prompt3, max_tokens=1000)
    print_test("СКЛАДНА ГЕНЕРАЦІЯ (алгоритм)", result3)
    results.append({"test": "complex_generation_algorithm", **result3})
    
    # === ТЕСТ 4: САМОАНАЛІЗ — оцінка власної відповіді ===
    print("\n\n🔍 ТЕСТ 4: САМОАНАЛІЗ — оціни свою відповідь")
    prompt4 = """
    Ось моя відповідь на питання "Що таке рекурсія?":
    
    "Рекурсія — це коли функція викликає сама себе. 
    Наприклад, факторіал: n! = n * (n-1)!. 
    Це корисно для обчислення факторіалу."
    
    Тепер проаналізуй ЦЮ відповідь якби ти був експертом:
    1. Що в ній правильно?
    2. Чого не вистачає?
    3. Які є недоліки в поясненні?
    4. Як би ти покращив це пояснення?
    5. Чи є помилки в розумінні?
    
    Будь критичним та детальним.
    """
    result4 = test_quality(prompt4, max_tokens=700)
    print_test("САМОАНАЛІЗ власної відповіді", result4)
    results.append({"test": "self_analysis_answer", **result4})
    
    # === ТЕСТ 5: ДОВГА ГЕНЕРАЦІЯ — детальний аналіз ===
    print("\n\n🔍 ТЕСТ 5: ДОВГА ГЕНЕРАЦІЯ — детальний аналіз")
    prompt5 = """
    Напиши детальний аналіз архітектури Transformer для початківця.
    
    Структура:
    1. Вступ: що таке Transformer і навіша він
    2. Етапи: токенізація, ембеддінги, позиційне кодування
    3. Self-attention: крок за кроком з прикладом
    4. Multi-head attention: навіщо кілька голів
    5. Feed-forward network: роль у архітектурі
    6. Residual connections та layer normalization
    7. Encoder vs Decoder: відмінності
    8. Сучасні варіації: BERT, GPT, T5
    9. Переваги та недоліки
    10. Висновок
    
    Кожний розділ: 2-3 абзаци з прикладами де потрібно.
    Загальна довжина: 1500-2000 слів.
    """
    result5 = test_quality(prompt5, max_tokens=2000)
    print_test("ДОВГА ГЕНЕРАЦІЯ (аналіз)", result5)
    results.append({"test": "long_generation_analysis", **result5})
    
    # === ПІДСУМОК ===
    print("\n\n" + "="*100)
    print("ПІДСУМОК ТЕСТІВ ЯКОСТІ:")
    print("="*100)
    
    for r in results:
        test_name = r.get("test", "unknown")
        if r["success"]:
            print(f"  ✅ {test_name:<35}: {r['tok/s']:>5.1f} tok/s, {r['tokens']:>4} токенів")
        else:
            print(f"  ❌ {test_name:<35}: ПОМИЛКА — {r['error']}")
    
    # Зберегти результати
    output_file = f"/home/antonio/.hermes/cache/scratch/quality_test_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(output_file, "w") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    
    print(f"\n✅ Повні результати збережено: {output_file}")
    print("="*100)

if __name__ == "__main__":
    main()
