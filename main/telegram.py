# main/telegram_bot.py
import os
import telebot
from django.conf import settings

TOKEN = getattr(settings, "7409547669:AAHAqTl9893hgZq1gAvYCceLrZqnx82uif0", None)
bot = telebot.TeleBot(TOKEN) if TOKEN else None

def send_message(chat_id, text):
    """Простая отправка текста в Telegram. Возвращает объект сообщения или выбрасывает исключение."""
    if not bot:
        raise RuntimeError("Telegram bot token is not configured")
    return bot.send_message(chat_id, text)

def send_message_safe(chat_id, text):
    """Безопасно: ловит ошибки и возвращает (ok, error)."""
    try:
        msg = send_message(chat_id, text)
        return True, msg
    except Exception as e:
        # тут можно логировать e
        return False, str(e)
