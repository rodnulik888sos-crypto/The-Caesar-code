alphabet_RU = 'АБВГДЕЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ'
alphabet_ru = 'абвгдежзийклмнопрстуфхцчшщъыьэюя'
alphabet_EN = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
alphabet_en = 'abcdefghijklmnopqrstuvwxyz'

print('Привет, тут ты сможешь зашифровать свое письмо шифром "Цезаря".')
print('Зашифровать ты можешь любое слово или предложение состоящие из RU или EN шрифта.')
print('Работает он так - вы пишите свое предложение, а затем кол-во сдвигов в алфовите.')
print('Например: если написать слово "Привет" и кол-во сдвигов поставить 3, то получиться - "Тулеих"')

s = input('Введите ваше предложение: ')


#защита от дурака
total = 0
def def_dyrak (num):
    global total
    for i in range(1,101):
        if num == str(i):
            total += 1
            return total
while total != 1:
    otstup = input('Введите кол-во отступов от 1 до 100: ')
    def_dyrak(otstup)
otstup = int(otstup) + 1
chet_space = s.count(' ')

n_s = ''

#сдвиг предложения (кодирование в шрифт цезаря)
for i in s:      
    # проверяем есть ли эта буква в коком то из алфовитов
    if i in alphabet_RU:
        # если есть то находим в каком индексе находится эта буква в алфавите и добавляем заданный пользователем отступ
        ind = alphabet_RU.index(i) + otstup
        # если индекс больше чем всего символом в алфавите, то вычитаем из него кол-во  симвобом алфовита т.е если индекс равен 100 в русский алфовит равен 32 без буквы ё то вычитаем из 100 32 и так до тех пор пока индекс равен от 1 до 32
        while ind > len(alphabet_RU):
            ind -= len(alphabet_RU)
        # добовляем в новую строку символ уже с заданным отспутом
        n_s += alphabet_RU[ind - 1]  
        
    if i in alphabet_ru:
        ind = alphabet_ru.index(i) + otstup
        while ind > len(alphabet_ru):
            ind -= len(alphabet_ru)
        n_s += alphabet_ru[ind - 1]
        
    if i in alphabet_EN:
        ind = alphabet_EN.index(i) + otstup
        while ind > len(alphabet_EN):
            ind -= len(alphabet_EN)
        n_s += alphabet_EN[ind - 1] 
 
    if i in alphabet_en:
        ind = alphabet_en.index(i) + otstup
        while ind > len(alphabet_en):
            ind -= len(alphabet_en)
        n_s += alphabet_en[ind - 1]
    # если в тексте нету того згначения что и в алфовитах допустим "знак запятой(,)" то просто добавляем его в новую строку        
    if i not in alphabet_RU and i not in alphabet_ru and i not in alphabet_en and i not in alphabet_EN:
        n_s += i
#вывод получившегося шифра 

print(f'Ваш шифр: {n_s}')