from datetime import datetime, timezone
from pathlib import Path
from time import sleep
from uuid import uuid4


STATUS_FILE = Path("/shared/status.txt")
TEMP_FILE = STATUS_FILE.with_suffix(".tmp")


def main():
    identifier = uuid4()

    while True:
        timestamp = datetime.now(timezone.utc).isoformat()
        line = f"{timestamp}: {identifier}\n"

        TEMP_FILE.write_text(line, encoding="utf-8")
        TEMP_FILE.replace(STATUS_FILE)
        print(line, end="", flush=True)

        sleep(5)


if __name__ == "__main__":
    main()