# Импортируем необходимые библиотеки
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

# Функция для обработки команды /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
# Формируем сообщение с нужным текстом
message = (
"🐸 Ква! Я Жабот и рад помочь тебе!\n\n"
"Для подачи заявки на сервер открой приложение toadapp по кнопке снизу! "
"Если используешь наш лаунчер, не забудь зарегистрироваться по кнопке ниже!\n\n"
"Пожалуйста, не удаляй меня и не блокируй, в этот чат придёт уведомление о твоей заявке!"
)

# Отправляем сообщение пользователю
await update.message.reply_text(message)

# Основная функция для запуска бота
async def main():
# Создаем приложение бота
app = Application.builder().token("ВАШ_ТОКЕН_БОТА").build()

# Добавляем обработчик команды /start
app.add_handler(CommandHandler("start", start))

# Запускаем бота
await app.start()
await app.updater.start_polling()
await app.updater.start_webhook()
await app.idle()

# Точка входа в программу
if __name__ == '__main__':
# Запускаем асинхронную функцию main
from telegram.ext import Application
Application.run_async(main())
