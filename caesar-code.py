import string

#هذه فنكشن لتشفير كلمة او جملة
def caesar_code(word, shift):
    #هنا يوجد متغرين لحغظ الاحرف الكبيرة و الصغيرة و متغير فارغ
    letters_lower = string.ascii_lowercase 
    letters_upper = string.ascii_uppercase
    Caesar_word=""

    #دالة تكرار تحلل حرف تلو الاخر
    for i in word:
        #لو كان الحرف من ضمن الاحرف الصغيرة يتم تشفيره او فك تشفيره واضافته لمتغير جديد
        if (i in letters_lower):
            letters_index = (letters_lower.index(i)+shift) % 26
            Caesar_word += letters_lower[letters_index]

        #لو كان الحرف من ضمن الاحرف الكبيرة يتم تشفيره او فك تشفيره واضافته لمتغير جديد
        elif (i in letters_upper):
            letters_index = (letters_upper.index(i)+shift) % 26
            Caesar_word += letters_upper[letters_index]

        #لو كان مسافة او اي رمز اخر يتم اضافته لمتغير جديد
        else:
            Caesar_word += i
    print(Caesar_word)



input("""
                    ,------------.
                   ( Caesar Code! )
                    `------------'
                   O
                  o
               ,-.
             .:\ '`-.
             |:|  __ b
              `;-(
             ,'  |
            ( \|||_
     ,-----(.-''--``-------.
    /_______`'______________\
   /                      \n""")


while True:
    option = int(input("""
               Please choose a number: 
               1. Encrypt a word or phrase.
               2. Decrypt?:- """))

    user_input = input("Please enter the word or phrase you want to convert:- ")
    mov = int (input("Please enter a number to calculate the encryption amount (shift):- "))

    if option == 1:
        caesar_code(user_input , mov)
        break
    elif option == 2:
        caesar_code(user_input , -mov)
        break
    else:
        input("An error occurred. Please press Enter to try again and choose either 1 or 2.")
        continue
##karim_kridi
##ENG_syria

