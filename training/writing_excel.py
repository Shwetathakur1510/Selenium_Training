'''
openpyxl:- To write into the excel file, we use openpyxl
To install openpyxl --> pip install openpyxl

'''

from openpyxl import Workbook

## initialize the excel file
workbook = Workbook()

## initialize worksheet
worksheet = workbook.active

## set the title for the worksheet(optional)
worksheet.title = 'personal'

## enter the data
worksheet['A1'] = 'name'
worksheet['B1']= 'place'
worksheet['C1']= 'phone_num'
worksheet['D1']= 'email_id'
worksheet['E1']= 'gender'

##
data_list =[
    ['Shweta','Bihar','9858488585','shw123@gmail.com','female'],
    ['Ram','Ayodhya','9858454398','ram123@gmail.com','male'],
    ['Shyam','Mathura','9858485685','shyam123@gmail.com','male'],
    ['Radha','Vrindavan','985888585','radhya123@gmail.com','female'],
    ['Sita','Mithila','9858486885','siya123@gmail.com','female']

]

for data in data_list:
    worksheet.append(data)

# ## save the excel file
# workbook.save('candidate_details.xlsx')

## save the excel file in different location
workbook.save(r'C:\Users\hp\PycharmProjects\Selenium_Training\files\candidate_details1.xlsx')




















