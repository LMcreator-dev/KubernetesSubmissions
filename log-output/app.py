from datetime import datetime, timezone
from time import sleep
from uuid import uuid4

identifier = uuid4()

while True:
    timestamp = datetime.now(timezone.utc).isoformat()
    print(f"{timestamp}: {identifier}", flush=True)
    sleep(5)