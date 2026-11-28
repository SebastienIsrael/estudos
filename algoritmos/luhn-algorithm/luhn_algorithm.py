def verify_card_number(string):
    string = string.translate(str.maketrans('','', '- '))

    total = 0
    for index, s in  enumerate(string[:-1], 1):
        number = int(s)
        if len(string) % 2 == 0:
            if index % 2 == 0:
                total += number
            else: 
                total += number * 2 if number * 2 < 9 else number * 2 - 9
        else:
            if index % 2 == 0:
                total += number * 2 if number * 2 < 9 else number * 2 - 9
                
            else: 
                total += number
    total += int(string[-1])
                

    return 'VALID!' if total % 10 == 0 else 'INVALID!' 
    
    

# print(verify_card_number('3-5-3-5-3-5-3-5-3-5 9'))
print(verify_card_number('453914889'))
print(verify_card_number('4111-1111-1111-1111'))
print(verify_card_number('1234 5678 9012 3456'))

# print(verify_card_number('453914881'))

# print(verify_card_number('s f s f s f s f d'))
# print(verify_card_number('f s f s f s f s f d'))
