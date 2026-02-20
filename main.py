from datetime import date , time , datetime
today = date.today()
now = datetime.now()
print("todays date is",today)
print("\ncurent date and time is", now)
print("\ndate components",today.year , today.month, today.day)
#calender module
import calendar
tif=int(input("enter a number"))
print(calendar.calendar(tif))
print(calendar.isleap(tif))
print(calendar.month(2015,12))