import os
from dotenv import load_dotenv
import requests
import time
from typing import List
from models.stocks_report_model import WildberriesStockReportModel

load_dotenv()

class WildberriesAPIService:
    def __init__(self):
        self.base_url = os.getenv('WB_API_URL')
        self.token = os.getenv('WB_API_TOKEN')
        self.headers = {
            'Authorization': self.token,
            'Content-Type': 'application/json'
        }
    
    def get_stock_report(self):
        all_reports = []
        date_from = "2019-06-20"

        # Читаю порционно, чтобы получилось универсальное решение, так как в документации указано "Для одного 
        # ответа в системе установлено условное ограничение 60000 строк. Поэтому, чтобы получить все остатки,
        # может потребоваться более, чем один запрос. Во втором и далее запросе в параметре dateFrom используйте
        # полное значение поля lastChangeDate из последней строки ответа на предыдущий запрос. Если в ответе 
        # отдаётся пустой массив [], все остатки уже выгружены". У Вас записей не так много, поэтому можно 
        # обойтись без цикла.
        while True:
            chunk = self.__get_stock_report_chunk(date_from)
            if not chunk:
                break
                
            all_reports.extend(chunk)
            date_from = self.__get_last_change_date(chunk)
            
            if not date_from:
                break

            # Ограничение 1 запрос в минуту
            time.sleep(60)
            
        return all_reports
    
    def __get_stock_report_chunk(self, date_from: str):
        url = f"{self.base_url}/stocks?dateFrom={date_from}"

        try:
            response = requests.get(url, headers=self.headers, timeout=30)
            response.raise_for_status()
            
            data = response.json()

            return self.__parse_report(data)
            
        except requests.exceptions.RequestException as e:
            print(f"Ошибка при запросе к API Wildberries: {e}")
            return None 
    
    def __parse_report(self, data):
        reports = []
        for item in data:
            report = WildberriesStockReportModel(
                supplierArticle=item.get('supplierArticle', ''),
                nmId=item.get('nmId', 0),
                barcode=item.get('barcode', ''),
                warehouseName=item.get('warehouseName', ''),
                quantity=item.get('quantity', 0),
                inWayToClient=item.get('inWayToClient', 0),
                inWayFromClient=item.get('inWayFromClient', 0),
                quantityFull=item.get('quantityFull', 0),
                category=item.get('category', ''),
                subject=item.get('subject', ''),
                brand=item.get('brand', ''),
                techSize=item.get('techSize', ''),
                lastChangeDate=item.get('lastChangeDate') 
            )
            reports.append(report)

        return reports
    
    def __get_last_change_date(self, batch: List[WildberriesStockReportModel]):
        """Извлекает lastChangeDate из последней записи"""
        return batch[-1].lastChangeDate if batch and batch[-1].lastChangeDate else None