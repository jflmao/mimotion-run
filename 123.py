from datetime import datetime
from zoneinfo import ZoneInfo

hour = datetime.now(ZoneInfo("Asia/Shanghai")).hour
print(f"东八区当前小时：{hour}")
