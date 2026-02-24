import phonenumbers
import random
from datetime import datetime
import os

os.system('cls' if os.name == 'nt' else 'clear')

current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def data():
    os.system('cls' if os.name == 'nt' else 'clear')

    print('''
                    Just one step separates you from the steering wheel of your new BMW: accelerate towards your dream! 
          ''')

    while True: 
        first_name = input('''
Your First Name: ''')
        
        confirmation = int(input(f'''
Is your first name correct? "{first_name}"
1 - Yes
2 - No
'''))
        if confirmation == 1:
            print('Continuing your order')
            break

        elif confirmation == 2:
            print('Returning')
        
        else:
            print('Enter valid Information!')
            

    while True:    
        last_name = input('''
Your last name: ''')
        confirmation2 = int(input(f'''
Is your Last Name correct? "{last_name}"
1 - Yes
2 - No 
'''))
        if confirmation2 == 1:
            print('Continuing yor order')
            break
        
        elif confirmation2 == 2:
            print('Returning')

        else:
            ('Enter valid information!')

    while True:
        number = input('''
                     Enter a contact number: Example +5561912345678
''')

        confirmation3 = int(input(f'''
Is your number correct? "{number}" 
1 - Yes
2 - No 
'''))
        match confirmation3:
            case 1:
                try:
                    phone = phonenumbers.parse(number, None)

                    if phonenumbers.is_valid_number(phone):
                        print(f'Valid number: {phonenumbers.format_number (phone, phonenumbers.PhoneNumberFormat.INTERNATIONAL)}')
                        contact_number = number
                        break
                    
                    else:
                        print('Invalid number. Please try again!')

                except phonenumbers.NumberParseException as e:
                    print(f'Error: {e}. Please enter a valid number.')

            case 2:
                print('returning')


    order_number = ''.join(str(random.randint(0, 9)) for _ in range(10))

    full_name = f"{first_name} {last_name}"


    print(f'''
                                    🎉 Congratulations on your new BMW! 🎉
          
Dear {full_name},
           
We are thrilled to celebrate this special milestone with you. Your BMW is not just a car—it’s a masterpiece that embodies luxury, performance, and cutting-edge innovation.
 
📋 **Order Details**
Order Number: {order_number}
 
Please keep this number safe, as it will be required for future reference or assistance regarding your purchase.

Enjoy every journey with unmatched comfort, safety, and, of course, style. Let this achievement be the start of many adventures and unforgettable memories.

Thank you for choosing BMW. Welcome to the family!

                                            Purchase Date: {current_time}
                                            Thank you for being part of our story!
 
''')
    
    return {
    'firstname': first_name,
    'lastname': last_name,
    'contactnumber': contact_number,
    'number_register': order_number
    }

def main_data():
    user_data = data()
    return user_data