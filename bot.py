import requests
import time

# Твой токен уже тут, но лучше проверь, что он на месте
import os
TOKEN = os.getenv("TELEGRAM_TOKEN")

def send_message(chat_id, text):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    payload = {"chat_id": chat_id, "text": text}
    try:
        requests.post(url, json=payload, timeout=10)
    except Exception as e:
        print(f"Ошибка отправки: {e}")

print("Бот запущен... Жду сообщений.")

# Переменная для хранения ID последнего обработанного сообщения
last_update_id = None

while True:
    try:
        # Получаем новые сообщения
        url = f"https://api.telegram.org/bot{TOKEN}/getUpdates"
        params = {"timeout": 20}
        if last_update_id:
            params["offset"] = last_update_id + 1
            
        response = requests.get(url, params=params, timeout=30).json()
        
        if response.get("ok") and response.get("result"):
            for update in response["result"]:
                last_update_id = update["update_id"]
                
                # Проверяем, есть ли сообщение (а не, например, просто вступление в группу)
                message = update.get("message")
                if message:
                    chat_id = message["chat"]["id"]
                    text = message.get("text", "")
                    
                    # Если нажали /start или написали что-то
                    if text == "/start" or text:
                        send_message(chat_id, "Привет! Я твой бот на requests. Рад видеть!")
                        
    except Exception as e:
        print(f"Произошла ошибка в цикле: {e}")
        time.sleep(5)  # Пауза перед повторной попыткой, чтобы не спамить запросами
