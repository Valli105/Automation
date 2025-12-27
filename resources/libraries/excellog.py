import os
import datetime
from openpyxl import load_workbook, Workbook
from openpyxl.styles import Font

def CreateLog(logname):
    date_stamp = datetime.datetime.now().strftime("%Y-%m-%d-%H%M%S")
    result_file = f"{logname}_{date_stamp}.xlsx"

#currval = os.getcwd()
#expval = currval.replace("libraries", "ResultLogs")
    expval = os.path.join(os.getcwd(), "resultlog")
    if not os.path.exists(expval):
        os.makedirs(expval)

    resultfile = os.path.join(expval, result_file)

    wb = Workbook()
    ws = wb.active
    ws.title = "ExecutionReport"

    headers = [
        "TS_No", "TestScenarioDescription", "ExpectedResult",
        "ActualResult", "Result", "Comments", "StartTime", "EndTime"
    ]
    ws.append(headers)

    for cell in ws[1]:
        cell.font = Font(bold=True)

    wb.save(resultfile)
    return resultfile

def RunReport(logs, tscena, expected, actual, status, start, end, addcmt):
    wb = load_workbook(logs)
    ws = wb.active
    row = ws.max_row + 1

    ws.cell(row=row, column=1, value=row - 1)
    ws.cell(row=row, column=2, value=tscena)
    ws.cell(row=row, column=3, value=expected)
    ws.cell(row=row, column=4, value=actual)
    ws.cell(row=row, column=5, value=status)
    ws.cell(row=row, column=6, value=addcmt)
    ws.cell(row=row, column=7, value=start)
    ws.cell(row=row, column=8, value=end)

    wb.save(logs)
    return row - 1
