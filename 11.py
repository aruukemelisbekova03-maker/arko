#file = open('notes.txt', 'r')
#content = file.read()
#print(content)
#file.close()


#file = open('test.txt', 'w')
#file.write('test')
#file = open('test.txt', 'r')
#content = file.read()
#print(content)
#file.close()


#with open('test.txt', 'a') as file:
   # file.write('\nghfhytgrfhg')


#lst = ["thise my name: ", "\n my name is Aruuke"]
#with open('test.txt', 'a') as file:
   # file.writelines(lst)

from datetime import *
print("Здравствуйте, напишите свой вопрос\nнаш бот ответит вам")
while True:
    questions = input( "Ваш запрос: ").capitalize()

    time = datetime.now()
    if questions == "Чем занят":
        print("Бот: Разговариваю с вами!")

    elif questions == "Сколько сейчас время":
        print(f"Бот: Сейчас {time}")
    elif questions == "Как тебя зовут":
        print("Бот: Меня зовут Бот")
    else:
        print("Я вас не понимаю")




