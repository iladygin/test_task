import os
import psycopg2
from psycopg2.extras import execute_values
from typing import List
from dotenv import load_dotenv
from models.stocks_report_model import WildberriesStockReportModel

load_dotenv()

class DatabaseService:
    def __init__(self):
        self.connection = None
        
    def __get_connection(self):
        if not self.connection or self.connection.closed:
            self.connection = psycopg2.connect(
                host=os.getenv('DB_HOST'),
                port=os.getenv('DB_PORT'),
                database=os.getenv('DB_NAME'),
                user=os.getenv('DB_USER'),
                password=os.getenv('DB_PASSWORD')
            )
        return self.connection
    
    def create_table(self):
        create_table_query = """
        CREATE TABLE IF NOT EXISTS wildberries_reports (
            id SERIAL PRIMARY KEY,
            supplierArticle VARCHAR(255),
            nmId INTEGER UNIQUE NOT NULL,
            barcode VARCHAR(255),
            warehouseName VARCHAR(255),
            quantity INTEGER,
            inWayToClient INTEGER,
            inWayFromClient INTEGER,
            quantityFull INTEGER,
            category VARCHAR(255),
            subject VARCHAR(255),
            brand VARCHAR(255),
            techSize VARCHAR(50)
        );
        CREATE INDEX IF NOT EXISTS idx_nmId ON wildberries_reports(nmId);
        """
        with self.__get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(create_table_query)
                conn.commit()
    
    def upsert_reports(self, reports: List[WildberriesStockReportModel]):
        if not reports:
            print("Нет данных для вставки в таблицу")
            return
        
        reports = self.__duplication_check(reports)
        
        query = """
        INSERT INTO wildberries_reports 
            (supplierArticle, nmId, barcode, warehouseName, quantity, 
             inWayToClient, inWayFromClient, quantityFull, category, 
             subject, brand, techSize)
        VALUES %s
        ON CONFLICT (nmId) 
        DO UPDATE SET
            supplierArticle = EXCLUDED.supplierArticle,
            barcode = EXCLUDED.barcode,
            warehouseName = EXCLUDED.warehouseName,
            quantity = EXCLUDED.quantity,
            inWayToClient = EXCLUDED.inWayToClient,
            inWayFromClient = EXCLUDED.inWayFromClient,
            quantityFull = EXCLUDED.quantityFull,
            category = EXCLUDED.category,
            subject = EXCLUDED.subject,
            brand = EXCLUDED.brand,
            techSize = EXCLUDED.techSize
        """
        with self.__get_connection() as conn:
            with conn.cursor() as cursor:
                execute_values(cursor, query, [report.to_tuple() for report in reports])
                conn.commit()

        return len(reports)

    def __duplication_check(self, reports: List[WildberriesStockReportModel]):
        unique_reports = {}
        for report in reports:
            unique_reports[report.nmId] = report
        
        return list(unique_reports.values())   