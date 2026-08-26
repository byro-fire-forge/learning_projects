from time import sleep


def encryption(direction:str,language:str,step:int,text:str) -> str:
    """
    Шифриует или дешифрует текст
    с помощью шифра Цезаря
    """
    if direction=="1":
        text_encrypted=[]
        if language=="1":
                for i in text:
                    if i.isupper():
                        text_encrypted.append(chr(((ord(i)-ord("А")+step)%32)+ord("А")))
                    elif i.lower() and i.isalpha():
                        text_encrypted.append(chr(((ord(i)-ord("а")+step)%32)+ord("а")))
                    else:
                        text_encrypted.append(i)
        elif language=="2":
                        for i in text:
                            if i.isupper():
                                text_encrypted.append(chr(((ord(i)-ord("A")+step)%26)+ord("A")))
                            elif i.lower() and i.isalpha():
                                text_encrypted.append(chr(((ord(i)-ord("a")+step)%26)+ord("a")))
                            else:
                                text_encrypted.append(i)
        return("".join(text_encrypted))
    if direction=="2":
        text_decrypted =[]
        if language=="1":
            for i in text:
                if i.isupper():
                    text_decrypted .append(chr(((ord(i)-ord("А")-step)%32)+ord("А")))
                elif i.lower() and i.isalpha():
                    text_decrypted.append(chr(((ord(i)-ord("а")-step)%32)+ord("а")))
                else:
                    text_decrypted .append(i)
        elif language=="2":
            for i in text:
                if i.isupper():
                    text_decrypted .append(chr(((ord(i)-ord("A")-step)%26)+ord("A")))
                elif i.lower() and i.isalpha():
                    text_decrypted .append(chr(((ord(i)-ord("a")-step)%26)+ord("a")))
                else:
                    text_decrypted .append(i)                            
        return("".join(text_decrypted))            
        
def think() -> None:
    """
    Запускает анимацию размышлений
    """
    print('Думаю ',end='', flush=True)
    
    for _ in range(4):
        sleep(1)
        print('.', end='', flush=True)
        
    print()    

def main() -> None:
    print('Аве! Тебя приветствует мастер шифрования Цезаря!')
    while True:
        print('''Ты хочешь зашифровать, или расшифровать свое послание?
1 - зашифровать, 2 - расшифровать''')
        direction=input()
        print('''Хорошо же! На каком языке твое послание?
1 - русский, 2 - английский''')
        language=input()
        print('''Понял тебя, патриций! Теперь введи шаг сдвига.
Если не знаешь шага, введи 0, и я выдам тебе все''')
        step=int(input('Мой шаг: '))
        print('''Отлично!
Дай же мне текст, который надо зашифровать!''')
        text=input()
        print('И так, у меня есть все, что нужно! Удаляюсь для размышлений')
        think()
        break
    print(encryption(direction,language,step,text))

if __name__ == "__main__":
    main()
    input("Для выхода нажмите любую клавишу...")
    
