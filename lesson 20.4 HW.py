import json
from collections import defaultdict
from datetime import datetime

# Считываем данные из файла
with open('orders_july_2023.json', 'r', encoding='utf-8') as file:
    orders = json.load(file)

max_price = 0
max_order = ''
max_quantity = 0
max_quantity_order = ''
daily_order_count = defaultdict(int)
user_order_count = defaultdict(int)
user_total_spent = defaultdict(float)
total_price = 0
total_quantity = 0
order_count = 0

for order_num, order_data in orders.items():
    # Получаем данные заказа
    date_str = order_data['date']
    user_id = order_data['user_id']
    quantity = order_data['quantity']
    price = order_data['price']

    # Преобразуем дату в объект datetime
    order_date = datetime.strptime(date_str, '%Y-%d-%m')

    # Проверяем, что заказ сделан в июле
    if order_date.month == 7:
        # 1. Номер самого дорогого заказа за июль
        if price > max_price:
            max_price = price
            max_order = order_num

        # 2. Номер заказа с самым большим количеством товаров
        if quantity > max_quantity:
            max_quantity = quantity
            max_quantity_order = order_num

        # Заказы по дням
        daily_order_count[order_date.date()] += 1

        # Количество заказов от пользователей
        user_order_count[user_id] += 1

        # Общая стоимость заказов от пользователей
        user_total_spent[user_id] += price

        # Суммарная стоимость и количество заказов
        total_price += price
        total_quantity += quantity
        order_count += 1

# 3. День с наибольшим количеством заказов в июле
max_orders_day = max(daily_order_count, key=daily_order_count.get)

# 4. Пользователь с самым большим количеством заказов за июль
top_user_by_orders = max(user_order_count, key=user_order_count.get)

# 5. Пользователь с самой большой суммарной стоимостью заказов за июль
top_user_by_spending = max(user_total_spent, key=user_total_spent.get)

# 6. Средняя стоимость заказа в июле
average_order_price = total_price / order_count if order_count else 0

# 7. Средняя стоимость товаров в июле
average_item_price = total_price / total_quantity if total_quantity else 0

# Вывод результатов
print(f'Номер самого дорогого заказа за июль: {max_order}, стоимость заказа: {max_price}')
print(f'Номер заказа с самым большим количеством товаров: {max_quantity_order}, количество товаров: {max_quantity}')
print(f'День с наибольшим количеством заказов в июле: {max_orders_day}, количество заказов: {daily_order_count[max_orders_day]}')
print(f'Пользователь с самым большим количеством заказов: {top_user_by_orders}, количество заказов: {user_order_count[top_user_by_orders]}')
print(f'Пользователь с самой большой суммарной стоимостью заказов: {top_user_by_spending}, стоимость: {user_total_spent[top_user_by_spending]}')
print(f'Средняя стоимость заказа в июле: {average_order_price:.2f}')
print(f'Средняя стоимость товаров в июле: {average_item_price:.2f}')