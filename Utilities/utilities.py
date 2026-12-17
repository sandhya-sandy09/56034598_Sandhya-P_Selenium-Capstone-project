
from openpyxl import load_workbook
from pathlib import Path


class Utilities:

    @staticmethod
    def read_login_data():
        file_path = Path(__file__).resolve().parent.parent / "TestData.xlsx"
        workbook = load_workbook(file_path)
        sheet = workbook.active
        user_id = sheet["A2"].value
        password = sheet["B2"].value
        workbook.close()
        return user_id, password
