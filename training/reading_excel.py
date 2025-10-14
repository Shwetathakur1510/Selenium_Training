'''
xlrd  :  To read excel files we use xlrd

To install xlrd:--
     Go to command prompt-->   pip install xlrd==1.2.0

xlsx:- new version
xls:- old version

STEP 1:- import xlrd
STEP 2:- open the excel workbook
STEP 3:- open the worksheet
STEP 4:- Convert the sheet object to the generator object
STEP 5:-
'''

import xlrd

path = r'C:\Users\hp\PycharmProjects\Selenium_Training\files\candidate_details1.xlsx'

## open the excel workbook
excel_workbook = xlrd.open_workbook(path)
print(excel_workbook)               ## Book object

## open the worksheet
worksheet = excel_workbook.sheet_by_name('personal')
print(worksheet)                   ## sheet object

##  convert the sheet object to the generator object
rows = worksheet.get_rows()
print(rows)                       ## generator object

##-------------------------------------------------------------------------------
# for ele in rows:
#     print(ele)

##-----------------------------------------------------------------------------------
for ele in rows:
    print(ele[0].value,ele[1].value,ele[2].value,ele[3].value)













