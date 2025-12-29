from django.shortcuts import render

main_info = {
    "company_name": "BookWorld",
    "subtitle": "Магазин книг для души и разума",
}

contacts_info = {
    "phone": "+996 700 123 456",
    "email": "bookworld@mail.com",
    "address": "г. Бишкек, ул. Книголюбов, 15",
    "work_time": "Пн–Сб, 10:00–19:00"
}

def main_page(request): 

    featured_books = [
    "1984 - Джордж Оруэлл",
    "Мастер и Маргарита - Михаил Булгаков",
    "Маленький принц - Антуан де Сент-Экзюпери",
    "Преступление и наказание - Фёдор Достоевский",
    "Гарри Поттер и философский камень - Дж. К. Роулинг",
]

    context = {
        'company_name': main_info.get('company_name'),
        'subtitle': main_info.get('subtitle'),
        'featured_books': featured_books
        }

    return render(request, "main_page.html", context)

def contacts_page(request):

    context = {
        'company_name': main_info.get('company_name'),
        'phone': contacts_info.get('phone'),
        'email': contacts_info.get('email'),
        'address': contacts_info.get('address'),
        'work_time': contacts_info.get('work_time')
    }

    return render(request, 'contacts_page.html', context)

def catalog_page(request):

    catalog_books = [
    "1984 - Джордж Оруэлл",
    "Мастер и Маргарита - Михаил Булгаков",
    "Маленький принц - Антуан де Сент-Экзюпери",
    "Преступление и наказание - Фёдор Достоевский",
    "Гарри Поттер и философский камень - Дж. К. Роулинг",
    "Властелин колец - Дж. Р. Р. Толкин",
    "451° по Фаренгейту - Рэй Брэдбери",
    "Три товарища - Эрих Мария Ремарк",
    "Цветы для Элджернона - Дэниел Киз",
    "Атлант расправил плечи - Айн Рэнд",
    "Убить пересмешника - Харпер Ли",
    "Старик и море - Эрнест Хемингуэй",
    "Над пропастью во ржи - Джером Сэлинджер",
    "Дюна - Фрэнк Герберт",
    "Шантарам - Грегори Дэвид Робертс",
    "Портрет Дориана Грея - Оскар Уайльд",
    "Война и мир - Лев Толстой",
    "Анна Каренина - Лев Толстой",
    "Моби Дик - Герман Мелвилл",
    "О дивный новый мир - Олдос Хаксли",
    "Автостопом по галактике - Дуглас Адамс",
    "Собачье сердце - Михаил Булгаков",
    "Человек в поисках смысла - Виктор Франкл",
    "Алхимик - Пауло Коэльо",
    "Мы - Евгений Замятин",
    "Айвенго - Вальтер Скотт",
    "Граф Монте-Кристо - Александр Дюма",
    "Робинзон Крузо - Даниэль Дефо",
    "Фауст - Иоганн Вольфганг Гёте",
    "Идиот - Фёдор Достоевский"
]

    context = {
        'company_name': main_info.get('company_name'),
        'catalog_books': catalog_books
    }

    return render(request, 'catalog_page.html', context)