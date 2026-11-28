# datetime is pythons standard libray for working with dates and times, it has four core types timedelta for durations
#"""date--- calender date(year,month,day)
#time time of day( hour,minute,second, microsecond)
#datetime ----- date+time combined
#timedelta ---- A duration / difference
#
from datetime import date, time, datetime, timedelta
# date(year,month,day)
d = date(2024,3,15)
print(d)
print(d.year,d.month,d.day)

#time(hour,minute,second,microsecond)
t = time(14,30,15,500000)
print(t)
print(t.hour, t.minute, t.second)

# datetime(year, month, day, hour, minute, second, microsecond)
dt = datetime(2026,2,2,12,30,34,0)
print(dt)

# from individual date + time
dt = datetime.combine(d,t) # combine a date and a time
# or as the datetime for its parts
d2 = dt.date() # date object
t2 = dt.time() # time object


print("############### for current datetime of the system #################")
now  = datetime.now() #local time , naive (no timezone)
today = date.today() # today's date
utc_now = datetime.utcnow() # UTC, naive --deprecatedn in 3.12
print(now)
print(today)
print(utc_now)
print("modern prefered with timezone")
from datetime import timezone, timedelta
utc_now = datetime.now(timezone.utc)
print(utc_now)

dt = datetime(2025,3,15,14,30)
delta = timedelta(days=7, hours=3, minutes=30)
print(delta)
print(delta.days)
print(delta.seconds)
print(delta.total_seconds)

