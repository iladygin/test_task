from services.database import DatabaseService
from services.wildberries_api import WildberriesAPIService

def main():

    db_service = DatabaseService()
    wb_service = WildberriesAPIService()

    # Создание таблицы (если не существует)
    db_service.create_table()

    reports = wb_service.get_stock_report()
    
    if reports:
        unique_count = db_service.upsert_reports(reports)
        print(f"Успешно обработано {len(reports)} записей. "
              f"Уникальных - {unique_count}, отброшено - {len(reports) - unique_count}.")

    else:
        print("Не удалось получить данные из API")

if __name__ == "__main__":
    main()