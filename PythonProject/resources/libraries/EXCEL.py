import openpyxl

class ExcelLibrary:
    def get_test_data(self, sheet_name):
        wb = openpyxl.load_workbook('C:/Users/visha/PycharmProjects/PythonProject/testdata/input.xlsx')
        sheet = wb[sheet_name]
        cell = sheet.cell(row=1, column=1)
        print(cell.value)