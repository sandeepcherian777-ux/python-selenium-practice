import openpyxl

from Constant import constants


class Excelutility:
    def readUserData(self,rownumber,columnnumber):
        book = openpyxl.load_workbook(constants.excel_path)

        sheet = book.active
        if "LoginPage" in book.sheetnames:
            sheet = book.worksheets[0]
            userdata = sheet.cell(row=rownumber, column=columnnumber).value
        return userdata