import sys
from datetime import datetime
from zoneinfo import ZoneInfo, available_timezones

city = sys.argv[1]
zone = next(name for name in sorted(available_timezones()) if name.endswith("/" + city))
print(datetime.now(ZoneInfo(zone)).strftime("%H:%M"))
