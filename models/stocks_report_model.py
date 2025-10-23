from dataclasses import dataclass

@dataclass
class WildberriesStockReportModel:
    supplierArticle: str
    nmId: int
    barcode: str
    warehouseName: str
    quantity: int
    inWayToClient: int
    inWayFromClient: int
    quantityFull: int
    category: str
    subject: str
    brand: str
    techSize: str
    lastChangeDate: str = ""  
    
    def to_tuple(self) -> tuple:
        return (
            self.supplierArticle, self.nmId, self.barcode,
            self.warehouseName, self.quantity, self.inWayToClient,
            self.inWayFromClient, self.quantityFull, self.category,
            self.subject, self.brand, self.techSize
        )