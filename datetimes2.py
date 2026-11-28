from datetime import datetime, timezone, timedelta
from zoneinfo import ZoneInfo

# ISO strings( APIs, logs, JSON) -- prefer fromisoformat
dt = datetime.fromisoformat('2023-03-25T14:23:24+00:00')
print("json time: ",dt)

#common log formats- strptime
dt = datetime.strptime('2024-03-15 14:30:45', '%Y-%m-%d %H:%M:%S')
print("log format time: ",dt)

#Epoch seconds / millis very common in events, kafka, mobile SDKs)
dt = datetime.fromtimestamp(1710513045, tz = timezone.utc) # seconds
print("kafka, events time:", dt)
dt = datetime.fromtimestamp(323432423432/ 1000, tz = timezone.utc) # milliseconds
print(dt)
#normalize to aware UTC- you canonical storage form 
if dt.tzinfo is None:
    dt = dt.replace(tzinfo=timezone.utc) #only if source is known UTC
    print("canonical timezone: ", dt)

# or, safer for local-time sources:
dt = dt.astimezone(timezone.utc) #if already aware
print("local itme sources: ",dt)


