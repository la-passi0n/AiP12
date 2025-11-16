import json


def product_manager():
    try:
        with open('products2.json', 'r', encoding='utf-8') as file:
            data = json.load(file)
        products = data['products']
    except:
        products = []

    name = input("Название: ")
    price = int(input("Цена: "))
    weight = int(input("Вес: "))
    available = input("В наличии? (да/нет): ").lower() == 'да'

    new_product = {
        "name": name,
        "price": price,
        "weight": weight,
        "available": available
    }

    products.append(new_product)

    with open('products2.json', 'w', encoding='utf-8') as file:
        json.dump({"products": products}, file, ensure_ascii=False, indent=2)

    for product in products:
        status = "В наличии" if product['available'] else "Нет в наличии!"
        print(f"{product['name']} - {product['price']} руб. - {status}")

product_manager()