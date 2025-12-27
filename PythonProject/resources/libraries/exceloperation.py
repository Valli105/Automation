from openpyxl import load_workbook, Workbook



def getrowaddr(fileName, sheetname, column, expvalue):
    colmn = int(column)

    workbook = load_workbook(fileName, data_only=True)
    worksheet = workbook[sheetname]

    rowEndIndex = worksheet.max_row
    rowStartIndex = 2   # skip header row
    curr_row = rowStartIndex

    while curr_row <= rowEndIndex:
        value = worksheet.cell(row=curr_row, column=colmn+1).value
        if str(value).strip() == str(expvalue).strip():
            return curr_row
        curr_row += 1

    return None
