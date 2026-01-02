import requests
import csv
import io
import time
from loguru import logger



TOKEN = "y0__xDTzI-"  # OAuth-токен метрики
COUNTER_ID = ""  #ID счетчика, не цели

GOAL_ID = "start"  # Название цели

offline_conversions_buffer = []

def send_offline_conversion_FirstStart(UserId):
    global offline_conversions_buffer

    current_time = int(time.time())

    offline_conversions_buffer.append([UserId, GOAL_ID, current_time])

    logger.info(f"Добавлено в буфер: UserId={UserId}, Target={GOAL_ID}, DateTime={current_time}")
    logger.info(f"Текущий размер буфера: {len(offline_conversions_buffer)}")

    if len(offline_conversions_buffer) < 10:
        return

    url = f"https://api-metrika.yandex.net/management/v1/counter/{COUNTER_ID}/offline_conversions/upload"

    headers = {
        "Authorization": f"OAuth {TOKEN}",
    }

    output = io.StringIO()
    csv_writer = csv.writer(output, delimiter=',', quotechar='"', quoting=csv.QUOTE_MINIMAL)

    csv_writer.writerow(["UserId", "Target", "DateTime"])

    csv_writer.writerows(offline_conversions_buffer)

    output.seek(0)

    files = {'file': ('offline_conversions.csv', output, 'text/csv; charset=utf-8')}

    response = requests.post(url, headers=headers, files=files)

    if response.status_code == 200:
        logger.info("CSV с офлайн-конверсиями успешно отправлен!")
        offline_conversions_buffer.clear()
        logger.info(response.json())
    else:
        logger.error(f"Ошибка при отправке CSV: {response.json()}")


if __name__ == "__main__":
    for i in range(1, 11):
        send_offline_conversion_FirstStart(f"user_{i}")
