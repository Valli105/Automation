import os
import openpyxl
from datetime import datetime, timedelta
from openpyxl import load_workbook, Workbook
from openpyxl.styles import NamedStyle

class ExcelLibrary:

    VERSION = '0.0.1'

    def __init__(self, slash='/'):
        self.wb = None
        self.tb = None
        self.slash = slash
        self.tmpDir = os.path.abspath(os.path.join(__file__, os.path.pardir))

    def open_excel(self, fname):
        """Open the Excel file indicated by fname"""
        self.wb = openpyxl.load_workbook(fname)
        self.tb = self.wb   # FIX: assign workbook, not self

    def read_cell(self, row, column, index):
        """Return the value stored in the cell indicated by row and column"""
        sheet = self.wb.worksheets[int(index)]
        cv = sheet.cell(row=int(row), column=int(column)).value
        print(f'Cell {cv}!')
        return cv

    def put_number_to_cell(self, row, column, value):
        """Sets the value of the indicated cell to be
        the number given in the parameter.
        """
        if self.wb:
            sheet = self.wb.worksheets[0]
            cell = sheet.cell(row=int(row), column=int(column))

            if isinstance(cell.value, (int, float)):
                if not self.tb:
                    self.tb = load_workbook(self.wb.filename)

        if self.tb:
            sheet = self.tb.worksheets[0]
            cell = sheet.cell(row=int(row), column=int(column))
            cell.value = float(value)

            # Optional: mimic 'easyxf' styling with a basic NamedStyle
            if 'plain' not in self.tb.named_styles:
                plain = NamedStyle(name="plain")
                self.tb.add_named_style(plain)
            cell.style = "plain"

    def put_string_to_cell(self, row, column, value):
        """Sets the value of the indicated cell to be
        the string given in the parameter.
        """
        if self.wb:
            sheet = self.wb.worksheets[0]
            cell = sheet.cell(row=int(row), column=int(column))

            # Equivalent to XL_CELL_TEXT check
            if isinstance(cell.value, str):
                if not self.tb:
                    # mimic copy(self.wb) by reloading from file
                    self.tb = load_workbook(self.wb.filename)

        if self.tb:
            sheet = self.tb.worksheets[0]
            cell = sheet.cell(row=int(row), column=int(column))
            cell.value = str(value)

            # Mimic easyxf(' ') with a plain style
            if 'plain' not in self.tb.named_styles:
                plain = NamedStyle(name="plain")
                self.tb.add_named_style(plain)
            cell.style = "plain"

    def put_date_to_cell(self, row, column, value, dateFrm='DD.MM.YYYY'):
        """Sets the value of the indicated cell to be
        the date given in the parameter. The format of the resulting
        date may be given, too.
        """
        if self.wb:
            sheet = self.wb.worksheets[0]
            cell = sheet.cell(row=int(row), column=int(column))

            # Equivalent to XL_CELL_DATE check
            if isinstance(cell.value, datetime):
                if not self.tb:
                    # mimic copy(self.wb) by reloading from file
                    self.tb = load_workbook(self.wb.filename)

        if self.tb:
            # Parse incoming string "d.M.yyyy" → datetime
            print(value)
            dt = value.split('.')
            dti = [int(dt[2]), int(dt[1]), int(dt[0])]
            print(dt, dti)
            ymd = datetime(*dti)

            sheet = self.tb.worksheets[0]
            cell = sheet.cell(row=int(row), column=int(column))
            cell.value = ymd

            # Apply date format (similar to easyxf num_format_str)
            if 'plain_date' not in self.tb.named_styles:
                plain_date = NamedStyle(name="plain_date", number_format=dateFrm)
                self.tb.add_named_style(plain_date)
            cell.style = "plain_date"

    def modify_cell_with(self, row, column, op, val):
        """Modifies a number cell with the given operation and value"""
        sheet = self.wb.worksheets[0]
        cell = sheet.cell(row=int(row), column=int(column))
        curval = cell.value

        # Equivalent to XL_CELL_NUMBER check
        if isinstance(curval, (int, float)):
            if not self.tb:
                # mimic copy(self.wb) by reloading from file
                self.tb = load_workbook(self.wb.filename)

            sheet = self.tb.worksheets[0]
            modexpr = str(curval) + op + str(val)
            newval = eval(modexpr)

            cell = sheet.cell(row=int(row), column=int(column))
            cell.value = newval

            # Apply a plain style
            if 'plain' not in self.tb.named_styles:
                plain = NamedStyle(name="plain")
                self.tb.add_named_style(plain)
            cell.style = "plain"

    def add_to_date(self, row, column, numdays):
        """Adds a number of days to the date in the indicated cell."""
        sheet = self.wb.worksheets[0]
        cell = sheet.cell(row=int(row), column=int(column))

        if isinstance(cell.value, datetime):
            if not self.tb:
                self.tb = load_workbook(self.wb.filename)

            curval = cell.value
            newval = curval + timedelta(days=int(numdays))

            sheet = self.tb.worksheets[0]
            cell = sheet.cell(row=int(row), column=int(column))
            cell.value = newval

            if 'plain_date' not in self.tb.named_styles:
                plain_date = NamedStyle(name="plain_date", number_format="DD.MM.YY")
                self.tb.add_named_style(plain_date)
            cell.style = "plain_date"

    def subtract_from_date(self, row, column, numdays):
        """Subtracts a number of days from the date in the indicated cell."""
        sheet = self.wb.worksheets[0]
        cell = sheet.cell(row=int(row), column=int(column))

        if isinstance(cell.value, datetime):
            if not self.tb:
                self.tb = load_workbook(self.wb.filename)

            curval = cell.value
            newval = curval - timedelta(days=int(numdays))

            sheet = self.tb.worksheets[0]
            cell = sheet.cell(row=int(row), column=int(column))
            cell.value = newval

            if 'plain_date' not in self.tb.named_styles:
                plain_date = NamedStyle(name="plain_date", number_format="DD.MM.YY")
                self.tb.add_named_style(plain_date)
            cell.style = "plain_date"

    def save_excel(self, fname):
        """Save the Excel file indicated by fname"""
        print('*DEBUG* Got fname %s' % fname)
        # Save workbook to the given path
        self.tb.save(os.path.join(self.slash, self.tmpDir, fname))

    def create_excel(self):
        """Create a new Excel file with a default sheet"""
        self.tb = Workbook()
        # By default, openpyxl creates a sheet named "Sheet"
        # Rename it to match your original intent
        sheet = self.tb.active
        sheet.title = "Sheet1"

    def row_count(self, fname, index):
        """Return the number of rows in the sheet at given index"""
        print('Opening file at %s' % fname)
        self.wb = load_workbook(os.path.join(self.tmpDir, fname))
        sheet = self.wb.worksheets[int(index)]
        # openpyxl counts rows by max_row
        count = sheet.max_row
        return count

    def column_count(self, fname, index):
        """Return the number of columns in the sheet at given index"""
        print('Opening file at %s' % fname)
        self.wb = load_workbook(os.path.join(self.tmpDir, fname))
        sheet = self.wb.worksheets[int(index)]
        # openpyxl counts columns by max_column
        count = sheet.max_column
        return count



    def append_to_excel(self, FileName, index, Row, Col, Value):
        """Appends passed value to the specified FileName, within the cell specified by Row, Col"""
        # Load workbook
        wb = load_workbook(FileName)
        ws = wb.worksheets[int(index)]  # get sheet by index
        ws.cell(row=int(Row), column=int(Col)).value = Value
        wb.save(FileName)

    def write_into_excel(self, fname, SheetName, Row, Col, Value):
        """Writes passed value into the specified sheet and cell"""
        file_path = os.path.join(self.tmpDir, fname)
        wb = load_workbook(file_path)
        ws = wb[SheetName]  # get sheet by name
        ws.cell(row=int(Row), column=int(Col)).value = Value
        wb.save(file_path)

    def get_all_rows(fileName, sheetname):
        from openpyxl import load_workbook
        wb = load_workbook(fileName, data_only=True)
        sheet = wb[sheetname]
        rows = []
        for row in sheet.iter_rows(min_row=2, values_only=True):  # skip header
            rows.append(row)
        return rows

