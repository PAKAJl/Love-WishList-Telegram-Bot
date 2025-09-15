import telebot
from telebot import types
import db

token = '7513652867:AAGKtdq1oFJRvEbHtSWuGhHX2XO8FQ2dEu0'
bot = telebot.TeleBot(token)

@bot.message_handler(commands=['start'])
def start_message(message):
    print(message.chat.id)
    a = telebot.types.ReplyKeyboardRemove()
    bot.send_message(message.chat.id,'Привет', reply_markup=a)
    
    if (db.get_user(message.chat.id)):
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        create_main_buttons(message)
    else:
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        bot.send_message(message.chat.id,'Приятно познакомится, можешь добавить вещи в свой вишлист или подпишись на свою вторую половинку', start_buttons(markup))
        bot.register_next_step_handler(message,buttons_handler)
        

@bot.message_handler(content_types='text')
def buttons_handler(message):
    if message.text=='Подписаться на пользователя':
        check_subscribe(message)
        
    if message.text=='Добавить хотелку':
        bot.send_message(message.chat.id, text='Как мы ее подпишем?')
        bot.register_next_step_handler(message,wishlist_add1 )
    
    if message.text=='Посмотреть свой вишлист':
        list = db.get_wish_list(message.chat.id)
        string = ''
        number = 1
        for i in list:
            string +=str(number) + '. ' + i[0] + ' ' + i[1] + '\n'
            number+= 1
        bot.send_message(message.chat.id, text=string)
        
    if message.text=='Посмотреть хотелки половинки':
        id = str(db.get_sub_user(message.chat.id)[0][0])
        print(id)
        if(id != None):
            list = db.get_wish_list(id)
            string = ''
            if list != None:
                number = 1
                for i in list:
                    string +=str(number) + '. ' + i[0] + ' ' + i[1] + '\n'
                    number+= 1
            else:
                string = "Ничего нету("
            bot.send_message(message.chat.id, text=string)
        else:
            bot.send_message(message.chat.id, 'Вы не подписаны на половинку')
        
        

def wishlist_add1(message):
    db.create_wishlist_item(message.chat.id, message.text)
    id = message.chat.id
    name = message.text
    bot.send_message(message.chat.id, text='Теперь збрось мне ссылку на покупку')
    bot.register_next_step_handler(message,wishlist_add2, id, name )

def wishlist_add2(message, id, name):
    db.add_wishlist_item_url(id,name, message.text)
    bot.send_message(message.chat.id, text='Круто, мы добавили покупку в твой вишлист')
    
def check_subscribe(message):
    a = types.ReplyKeyboardRemove()
    bot.send_message(message.chat.id, text='Проверяем подписку...',reply_markup=a)
    print(db.get_sub_user(message.chat.id))
    if  (db.get_sub_user(message.chat.id)[0][0] != 'null'):
        print(db.get_sub_user(message.chat.id) != 'null')
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        bot.send_message(message.chat.id, text='Ты уже подписан на человека, хочешь отменить подписку?', reply_markup=yes_no_buttons(markup))
        bot.register_next_step_handler(message, unsub_dialog)
    else:
        bot.send_message(message.chat.id, text='Перешли мне сообщение твоей половинки')
        bot.register_next_step_handler(message,subscribe )
    
def unsub_dialog(message):
    a = types.ReplyKeyboardRemove()
    if message.text == 'Да':
        db.subscribe_user('null', message.chat.id);
        bot.send_message(message.chat.id, text='Хорошо, твоя подписка онулирована', reply_markup=a)
        create_main_buttons(message)
    else:
        bot.send_message(message.chat.id, text='Отлично!!! Продолжай пользоваться ботом', reply_markup=a)
        create_main_buttons(message)
        
def create_main_buttons(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    bot.send_message(message.chat.id, text='Выбирай, чем могу тебе служить', reply_markup=generic_buttons(markup))
    
def subscribe(message):
    if message.forward_from != None:
        db.subscribe_user(message.forward_from.id, message.chat.id)
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        bot.send_message(message.chat.id, text='Теперь вы можете увидеть виш лист', reply_markup=generic_buttons(markup))
    else:
        bot.send_message(message.chat.id, text='Что то не так, возможно пользовтель запретил видеть его вишлист')
        bot.register_next_step_handler(message,subscribe )

def start_buttons(markup):
    btn1 = types.KeyboardButton("Подписаться на пользователя")
    btn2 = types.KeyboardButton("Добавить хотелку")
    btn3 = types.KeyboardButton("Посмотреть свой вишлист")
    markup.add(btn1, btn2, btn3)
    return markup
    
def generic_buttons(markup):
    btn1 = types.KeyboardButton("Подписаться на пользователя")
    btn2 = types.KeyboardButton("Добавить хотелку")
    btn3 = types.KeyboardButton("Посмотреть хотелки половинки")
    btn4 = types.KeyboardButton("Посмотреть свой вишлист")
    markup.add(btn1, btn2, btn3, btn4)
    return markup

def yes_no_buttons(markup):
    btn1 = types.KeyboardButton("Да")
    btn2 = types.KeyboardButton("Нет")
    markup.add(btn1, btn2)
    return markup

bot.infinity_polling()