import numpy as np

def parse_value(input_str):
    """Парсит значение: поддерживает 1/9, 1/3, 0.5 и т.д."""
    input_str = input_str.strip().replace(',', '.')
    
    if '/' in input_str:
        try:
            parts = input_str.split('/')
            if len(parts) == 2:
                numerator = float(parts[0])
                denominator = float(parts[1])
                if denominator == 0:
                    return None
                return numerator / denominator
        except:
            return None
    
    try:
        value = float(input_str)
        return value
    except:
        return None

def get_input_matrix(size, prompt):
    """Получает матрицу парных сравнений от пользователя"""
    print(f"\n{prompt}")
    print("Введите значения по шкале Саати (1-9):")
    print("1 - равная важность, 3 - умеренное, 5 - существенное, 7 - значительное, 9 - абсолютное")
    
    matrix = np.ones((size, size))
    
    for i in range(size):
        for j in range(i + 1, size):
            while True:
                value_str = input(f"  {i+1} vs {j+1}: ")
                value = parse_value(value_str)
                
                if value is None:
                    print("Введите число (например: 3, 1/3, 0.5)")
                    continue
                
                if 0.111 <= value <= 9:
                    matrix[i][j] = value
                    matrix[j][i] = 1 / value
                    break
                else:
                    print("Введите значение от 1/9 до 9")
    
    return matrix

def calculate_weights(matrix):
    """Вычисляет веса методом собственного вектора"""
    col_sums = np.sum(matrix, axis=0)
    normalized = matrix / col_sums
    weights = np.mean(normalized, axis=1)
    
    n = len(matrix)
    lambda_max = np.sum(col_sums * weights)
    ci = (lambda_max - n) / (n - 1)
    ri_values = {1: 0, 2: 0, 3: 0.58, 4: 0.90, 5: 1.12, 6: 1.24, 7: 1.32, 8: 1.41, 9: 1.45, 10: 1.49}
    ri = ri_values.get(n, 1.49)
    cr = ci / ri if ri != 0 else 0
    
    return weights, cr

def main():
    print("=" * 60)
    print("МЕТОД АНАЛИЗА ИЕРАРХИЙ (МАИ) СААТИ")
    print("Выбор лучшей работы")
    print("=" * 60)
    
    # Ввод 5 критериев
    print("\n--- ШАГ 1: ВВОД КРИТЕРИЕВ ---")
    criteria = []
    for i in range(5):
        criterion = input(f"Введите критерий #{i+1}: ").strip()
        criteria.append(criterion)
    
    # Ввод 3 альтернатив (работ)
    print("\n--- ШАГ 2: ВВОД АЛЬТЕРНАТИВ (РАБОТ) ---")
    alternatives = []
    for i in range(3):
        alt = input(f"Введите работу (альтернативу) #{i+1}: ").strip()
        alternatives.append(alt)
    
    # Шаг 3: Сравнение критериев
    print("\n--- ШАГ 3: СРАВНЕНИЕ КРИТЕРИЕВ ---")
    print("Насколько важнее критерий слева по сравнению с критерием сверху?")
    criteria_matrix = get_input_matrix(5, "Матрица сравнения критериев:")
    criteria_weights, criteria_cr = calculate_weights(criteria_matrix)
    
    print("\nВеса критериев:")
    for i, (c, w) in enumerate(zip(criteria, criteria_weights)):
        print(f"  {c}: {w:.4f}")
    print(f"Индекс согласованности: {criteria_cr:.4f} ({'OK' if criteria_cr < 0.1 else 'Требует проверки!'})")
    
    # Шаг 4: Сравнение альтернатив по каждому критерию
    print("\n--- ШАГ 4: ОЦЕНКА АЛЬТЕРНАТИВ ПО КАЖДОМУ КРИТЕРИЮ ---")
    
    all_alt_weights = []
    
    for criterion in criteria:
        print(f"\n>>> По критерию: '{criterion}'")
        print("Насколько лучше работа слева по сравнению с работой сверху?")
        
        alt_matrix = get_input_matrix(3, f"Матрица сравнения работ по '{criterion}':")
        alt_weights, alt_cr = calculate_weights(alt_matrix)
        
        all_alt_weights.append(alt_weights)
        
        print(f"Оценки работ по '{criterion}':")
        for i, (a, w) in enumerate(zip(alternatives, alt_weights)):
            print(f"  {a}: {w:.4f}")
    
    # Шаг 5: Итоговый расчёт
    print("\n" + "=" * 60)
    print("--- ШАГ 5: ИТОГОВЫЙ РЕЗУЛЬТАТ ---")
    print("=" * 60)
    
    alt_matrix = np.array(all_alt_weights).T
    global_priorities = np.dot(alt_matrix, criteria_weights)
    
    print("\nГлобальные приоритеты работ:")
    results = []
    for i, (alt, priority) in enumerate(zip(alternatives, global_priorities)):
        print(f"  {i+1}. {alt}: {priority:.4f} ({priority*100:.2f}%)")
        results.append((alt, priority))
    
    results.sort(key=lambda x: x[1], reverse=True)
    
    print("\n" + "🏆" * 20)
    print(f"ЛУЧШИЙ ВАРИАНТ: {results[0][0]}")
    print(f"С приоритетом: {results[0][1]:.4f} ({results[0][1]*100:.2f}%)")
    print("🏆" * 20)
    
    print("\nРанжирование всех вариантов:")
    for i, (alt, priority) in enumerate(results, 1):
        marker = "🥇" if i == 1 else "🥈" if i == 2 else "🥉"
        print(f"{marker} {i}. {alt}: {priority:.4f}")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nПрограмма завершена.")