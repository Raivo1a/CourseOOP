from src.utils import display_vacancies, get_vacancies, save_vacancies


def user_interaction():
    """Функция для взаимодействия с пользователем"""
    search = input("Введите запрос: ")
    area = input("Введите ID города (для поиска по России ничего не вводите): ")
    if not area:
        area = "113"
    num_pages = int(input("Количество страниц для поиска: "))
    vacancies = get_vacancies(search, area, num_pages)

    if not vacancies:
        print("Нет вакансий, соответствующих запросу")
        return

    filename = "data/vacancies.json"
    save_vacancies(vacancies, filename)

    try:
        n = int(input("Сколько вакансий вы хотите увидеть в топе по зарплате: "))
        top_vacancies = sorted(vacancies, reverse=True)[:n]
        print(f"\nТоп {n} вакансий по зарплате:")
        display_vacancies(top_vacancies)
    except ValueError:
        print("Ошибка! Некорректный ввод")

    keyword = input("Введите ключевое слово для поиска: ")
    keyword_vacancies = [
        vacancy for vacancy in vacancies if vacancy.description and keyword.lower() in vacancy.description.lower()
    ]
    print(f"\nВакансии с ключевым словом '{keyword}':")
    display_vacancies(keyword_vacancies)
