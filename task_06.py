class Item:
    def __init__(self, name, cost, calories):
        self.name = name
        self.cost = cost
        self.calories = calories
        self.ratio = calories / cost  # співвідношення калорій до вартості


def greedy_algorithm(items: list[Item], capacity: int):
    # Сортування за спаданням співвідношення калорій до вартості
    items.sort(key=lambda x: x.ratio, reverse=True)

    total_calories = 0
    result = []
    for item in items:
        if capacity >= item.cost:  # якщо ще можемо купити
            capacity -= item.cost
            total_calories += item.calories
            result.append(item.name)
    return total_calories, result


def dynamic_programming(budget, items: list[Item]):
    num_items = len(items)
    # таблиця для макс. калорійності
    dp_table = [[0 for _ in range(budget + 1)] for _ in range(num_items + 1)]
    # таблиця для відстеження вибраних предметів
    item_selection = [[[] for _ in range(budget + 1)] for _ in range(num_items + 1)]

    for i in range(1, num_items + 1):
        for current_budget in range(budget + 1):
            food_cost = items[i - 1].cost
            food_calories = items[i - 1].calories

            if food_cost <= current_budget:
                # включаємо продукт
                include_calories = food_calories + dp_table[i - 1][current_budget - food_cost]
                # пропускаємо продукт
                exclude_calories = dp_table[i - 1][current_budget]

                if include_calories > exclude_calories:
                    dp_table[i][current_budget] = include_calories
                    item_selection[i][current_budget] = (
                        item_selection[i - 1][current_budget - food_cost] + [items[i - 1]]
                    )
                else:
                    dp_table[i][current_budget] = exclude_calories
                    item_selection[i][current_budget] = item_selection[i - 1][current_budget]
            else:
                dp_table[i][current_budget] = dp_table[i - 1][current_budget]
                item_selection[i][current_budget] = item_selection[i - 1][current_budget]

    max_calories = dp_table[num_items][budget]
    selected_items = item_selection[num_items][budget]
    selected_items_names = [item.name for item in selected_items]

    return max_calories, selected_items_names


# --- Дані про їжу ---
food_items = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350},
}

budget_capacity = 90

# --- Підготовка об’єктів Item ---
products = [Item(name, info['cost'], info['calories']) for name, info in food_items.items()]

# --- Динамічне програмування ---
max_calories, order = dynamic_programming(budget_capacity, products)
print(f'Результат через динамічне програмування: {max_calories} калорій')
print(f"Оптимальний набір продуктів: {', '.join(order)}")

# --- Жадібний алгоритм ---
total_calories, order = greedy_algorithm(products, budget_capacity)
print(f'\nРезультат через жадібний алгоритм: {total_calories} калорій')
print(f"Вибрані продукти: {', '.join(order)}")
