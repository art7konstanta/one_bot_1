from aiogram import Router, types, F
from aiogram.filters.command import Command
from aiogram.utils.keyboard import (ReplyKeyboardBuilder,
                                    InlineKeyboardBuilder)
from aiogram.types import (ReplyKeyboardRemove,
                           InlineKeyboardMarkup,
                           InlineKeyboardButton,
                           FSInputFile)


router = Router()
# создание команды старт
@router.message(Command('start'))
async def start(message: types.Message):
    # создаем объект билдера для Reply-клавиатуры
    builder1 = ReplyKeyboardBuilder()
    builder1.button(text='СТАРТ')
    builder1.adjust(1)
    await message.answer(
        'Нажимай на СТАРТ',
        reply_markup=builder1.as_markup(resize_keyboard=True))


# хендлер на обработку сообщения при нажатии кнопки старт
# высвечивается сообщение
@router.message(F.text == 'СТАРТ')
async def button_start(message: types.Message):
    text = ("Привет, это Татьяна Константинова.🫶\n"
            "Нажимай кнопку и забирай доступ к гайду\n"
            "Промты для GhatGPT 🎁\n\n\n"
            "Чтобы получить контент, подтверди, что ты\n"
            "ознакомлен(-на) с этими документами \n"
            "(это стандартная процедура для любого сайта, бота или "
            "опросника) и даешь согласие на:\n\n"
            "1. <a href='https://drive.google.com/file/d/1Wjun"
            "-YMn-5WNbCFu5NCpr1NwykxFi1r_/view?usp=sharing'> Политика "
            "обработки персональных данных </a>\n"
            "2. <a href='https://drive.google.com/file/d/1qXO1ctsG"
            "-3xny3A8NR5_1o5GNOM0vfSQ/view?usp=sharing'> Согласие на "
            "обработку персональных данных </a>\n"
            "3. <a href='https://drive.google.com/file/d/1r"
            "-xypJQ0K8e6cVUF7YfVWPxh8gvz6j2Y/view?usp=sharing'> "
            "Согласие на рекламную рассылку </a>"
            )
    # далее высвечивается кнопка с подтверждением (под сообщением)
    builder2 = InlineKeyboardBuilder()
    builder2.button(text='✅Подтверждаю', callback_data='yes')
    builder2.adjust(1)

    # Удаляем reply-клавиатуру и отправляем сообщение с инлайн-кнопкой
    await message.answer(
        text,
        parse_mode='HTML',
        reply_markup=builder2.as_markup())# Удаляем reply-клавиатуру

    # Удаляем reply-клавиатуру (кнопку СТАРТ)
    await message.answer(
        # можно отправить пустое сообщение или любое другое
        '',reply_markup=ReplyKeyboardRemove()
    )

# обработчик нажатия на кнопку подтверждения
@router.callback_query(F.data == 'yes')
async def button_yes(callback: types.CallbackQuery):
    # показываем уведомление
    await callback.answer('Подтверждение получено!',
                          show_alert=False)

    # создаем кнопку для получения гайда
    builder3 = InlineKeyboardBuilder()
    builder3.button(text='📚 Получить гайд', callback_data='get_guide')
    builder3.adjust(1)

    # отправляем сообщение с кнопкой для получения гайда
    await callback.message.answer(
        "Отлично! Теперь ты можешь получить доступ к гайду.\n\n"
        "Нажми на кнопку ниже, чтобы скачать материалы:",
        reply_markup=builder3.as_markup()
    )


GUIDE_FILE_ID = "BQACAgIAAxkBAAPtad5Ck6hz5HgTBZM7ztCVQvSihgEAAkGdAAJXzfFKuKQsDrJjNBc7BA"


@router.callback_query(F.data == 'get_guide')
async def button_get_guide(callback: types.CallbackQuery):
    await callback.answer('Отправляю гайд...', show_alert=False)

    # Отправляем файл по file_id
    await callback.message.answer_document(
        GUIDE_FILE_ID,  # можно передать просто строку с file_id
        caption="📘 Вот твой гайд!\n\nПодписывайся на мой телеграмм канал,"
                "в нем я регулярно выкладываю полезные посты,"
                "а так же новые гайды\n\n"
                "https://t.me/c/3641818509/11"
    )

