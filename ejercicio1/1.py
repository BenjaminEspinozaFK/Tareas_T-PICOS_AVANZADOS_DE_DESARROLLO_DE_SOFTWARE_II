# Refactorizado SRP
from datetime import datetime

# DataSource
class ReportDataSource:
    def get_data(self):
        return {"ventas": 1200, "fecha": str(datetime.now())}

# Formatter
class ReportFormatter:
    def format(self, data):
        return f"REPORTE: ventas={data['ventas']} fecha={data['fecha']}"

# Output
class FileOutput:
    def write(self, text):
        with open("reporte.txt", "w", encoding="utf-8") as f:
            f.write(text)

class ConsoleOutput:
    def write(self, text):
        print(text)

# Servicio orquestador
class ReportService:
    def __init__(self, data_source, formatter, outputs):
        self.data_source = data_source
        self.formatter = formatter
        self.outputs = outputs

    def run_report(self):
        data = self.data_source.get_data()
        text = self.formatter.format(data)
        for output in self.outputs:
            output.write(text)

if __name__ == "__main__":
    service = ReportService(ReportDataSource(), ReportFormatter(), [FileOutput(), ConsoleOutput()])
    service.run_report()