import openpyxl


def readUsernameData():
    book = openpyxl.load_workbook("C:\\Users\\user\\OneDrive - GUSCanada\\Desktop\\Python - selenium - class - 2025\\TestData.xlsx")
    sheet = book.active
    if "LoginPage" in book.sheetnames:
        sheet = book.worksheets[0]
        username = sheet.cell(row=2, column=1).value
    return username
print(readUsernameData())