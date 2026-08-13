#in the name of god
import random   

#محصولات فروشگاه {کد:{اسم:...,توضیحات:...,قیمت:...,موجودی:...}
products={
    1 : {'name':'brainy biscuit','description':'biscuit with delicious hazelnuts ,100 grams','price':10000,'inventory':10},
    2 : {'name':'stack biscuit','description':'diet multigrain biscuit ,110 grams','price':20000,'inventory':15},
    3 : {'name':'dietary biscuit','description':'with less sugar, 100 grams','price':5000,'inventory':10},
    4 : {'name':'wafer','description':'crispy,sweetand very thin ,50 grams','price':4000,'inventory':10},
    5 : {'name':'chocolate biscuit','description':'biscuit with chocolate cream ,200 grams','price':10000,'inventory':10},
    6 : {'name':'white chocolate','description':' it is made from cocoa butter ,300 grams','price':10000,'inventory':5},
    7 : {'name':'nutty chocolate','description':'very soft texture ,100 grams','price':10000,'inventory':10},
    8 : {'name':'korean candy','description':'a kind of sweet tasting pill,110 grams','price':20000,'inventory':20},
    9 : {'name':'dark chocotate','description':'contains a higher percentage of cocoa beans,200 grams','price':40000,'inventory':18},
    10 : {'name':'fruity toffee','description':'soft candy with nuts,500 grams','price':50000,'inventory':15},
    11 : {'name':'vinegar chips','description':'thinly sliced and fried potatoes ,165 grams','price':20000,'inventory':10},
    12 : {'name':'tomato chips','description':'thinly sliced and fried potatoes ,165 grams','price':20000,'inventory':10},
    13 : {'name':'salty chips','description':'thinly sliced and fried potatoes ,165 grams','price':20000,'inventory':10},
    14 : {'name':'spicy chips','description':'thinly sliced and fried potatoes ,165 grams','price':20000,'inventory':10},
    15 : {'name':'kettle chips','description':'thinly sliced and fried potatoes ,165 grams','price':20000,'inventory':10},
    16 : {'name':'salty puffs','description':'type of snack made from heated corn ,110 grams','price':25000,'inventory':15},
    17 : {'name':'puff pastry wheel','description':'type of snack made from heated corn ,150 grams','price':25000,'inventory':15},
    20 : {'name':'crunchy','description':'type of snack made from heated corn ,120 grams','price':30000,'inventory':16},
    21 : {'name':'fruit pastill','description':'type of small rubbery candy ,115 grams','price':15000,'inventory':17},
    22 : {'name':'heart pastill','description':'type of small rubbery candy ,115 grams','price':15000,'inventory':17},
    23 : {'name':'letters pastill','description':'type of small rubbery candy ,115 grams','price':15000,'inventory':17},
    24 : {'name':'puff puff marshmallow','description':'puffy and soft candy ,120 grams','price':20000,'inventory':18},
    25 : {'name':'fruit marshmallow','description':'puffy and soft candy ,120 grams','price':20000,'inventory':18},
    26 : {'name':'nut','description':'high fat or high protein plant seeds ,500 grams','price':100000,'inventory':20},
    27: {'name':'lavashak','description':'made from concentrated and solidified fruit juice ,100 grams','price':30000,'inventory':15},
    29: {'name':'chocolate croissant','description':'layered bread with filling ,125 grams','price':15000,'inventory':30},
    30: {'name':'cherry croissant','description':'layered bread with filling ,125 grams','price':17000,'inventory':30},
}

#نمایش محصولات به صورت جدولی 
def show_products(products):
    print('-'*107)
    print(f'|{"id":^5}|{"name":^22}|{"description":^65}|{"price":^10}|')
    print('-'*107)
    #با پیمایش روی کلید های دیکشنری محصولات را در صورتی که موجودی آنها صفر نشده باشد در هر سطر نمایش می دهیم
    for code in products: 
        if products[code]['inventory']!=0:
            print(f'|{code:^5}|{products[code]["name"]:^22}|{products[code]["description"]:^65}|{products[code]["price"]:^10}|')
    print('-'*107)


#سبد خرید
shopping_cart=dict() #{کد:تعداد}

#  اضافه کردن کالا به سبد خرید در صورت موجود بودن
def add_product_to_shopping_cart(products,code,quantity):
    #اگر سبد قبلا نهایی شده اجازه تغییر نیست
    if finalize:
        print("Your shopping cart has been finalized. You cannot modify it.")
        print('After paying the factor for your finalized shopping cart, you can access the new shopping cart.')
        return
        
    if code not in products:
        print('invalid code please enter correct code')
        return
    if quantity <= 0:
        print('quantity must be a positive integer')
        return
    #بررسی کافی بودن موجودی برای اضافه کردن محصول
    available_inventory = products[code]['inventory']     
    current_in_cart = shopping_cart.get(code, 0)   #اگر محصول در سبد خرید بود تعداد آن در غیر این صورت صفر 
    if current_in_cart + quantity <= available_inventory:
        shopping_cart[code] = current_in_cart + quantity
        print(f'{quantity} of code {code} ({products[code]["name"]}) added to shopping cart')
    else: #اگر کاربر بیشتر از موجودی محصولات بخواهد به سبد خرید اضافه کند پیام مناسب نمایش داده میشود
        if available_inventory==0:
            print('The product is not available')
        else:
            print(f'not enough inventory for product {code} ({products[code]["name"]}).')
            print(f'We have only {available_inventory}, you already have {current_in_cart} in cart, you asked for {quantity}.')
        
        
#پاک کردن محصول از سبد خرید با کد محصول 
def remove_product_from_shopping_cart(products,code):
    if finalize:
        print("Your shopping cart has been finalized. You cannot modify it.")
        print('After paying the factor for your finalized shopping cart, you can access the new shopping cart.')
        return
    if shopping_cart != {}:
        if code in shopping_cart:
            name = products[code]["name"]
            shopping_cart.pop(code) #پاک کردن محصول از دیکشنری سبد خرید با کد محصول
            print(f'{code}({name}) removed from shopping cart')
        else:    #اگر کد وارد شده اشتباه باشد پیام مورد نظر چاپ میکند
            print('invalid code please enter correct code')


#ویرایش سبد خرید
# افزایش یا کاهش محصول در سبد خرید 
#اگر مقدار به صفر برسد محصول حذف میشود
def edit_shopping_cart(products, code, decrease_quantity=0, increase_quantity=0):
    if finalize:
        print("Your shopping cart has been finalized. You cannot modify it.")
        print('After paying the factor for your finalized shopping cart, you can access the new shopping cart.')
        return
    # اگر سبد خالی باشد
    if shopping_cart == {}:
        print("Shopping cart is empty.")
        return
    # اگر کد محصول در سبد نباشد
    if code not in shopping_cart:
        print("invalid code please enter correct code")
        return
    current_quantity = shopping_cart[code]              # مقدار فعلی در سبد
    inventory_available = products[code]['inventory']  # موجودی انبار
    product_name = products[code]['name']         # اسم محصول
    # کاهش تعداد
    if decrease_quantity > 0:
        if decrease_quantity > current_quantity:
            print("Cannot decrease by more than current quantity in cart")
            return
        shopping_cart[code] -= decrease_quantity
        # اگر صفر شد از سبد حدف شود
        if shopping_cart[code] == 0:
            shopping_cart.pop(code)
            print(f"Product '{product_name}' removed from your shopping cart (quantity reached zero).")
        else:
            print(f"Successfully decreased quantity of '{product_name}' by {decrease_quantity}.")
        return
    # افزایش تعداد
    if increase_quantity > 0:
        requested_total = current_quantity + increase_quantity
        if requested_total > inventory_available:
            print(f"Not enough inventory for '{product_name}'.")
            print(f"We have only {inventory_available}, but you want {requested_total}.")
            return
        shopping_cart[code] += increase_quantity
        print(f"Successfully increased quantity of '{product_name}' by {increase_quantity}.")
        return

  
#نمایش سبد خرید به صورت جدولی      
def show_shopping_cart(shopping_cart):
    print('-'*18)
    print(f'|{"id":^5}|{"quantity":^10}|')
    print('-'*18)
    for code in shopping_cart:
        print(f'|{code:^5}|{shopping_cart[code]:^10}|')
    print('-'*18)
    
    
#نهایی سازی سبد خرید و کم کردن موجودی محصولات از انبار
def finalize_shopping_cart(shopping_cart):
    # بررسی موجودی برای همهٔ آیتم‌ها قبل از کم کردن
    for product_code in shopping_cart:
        requested_quantity = shopping_cart[product_code]
        available_inventory = products[product_code]['inventory']
        if requested_quantity > available_inventory:
            print(f"Not enough inventory for product {product_code} ({products[product_code]['name']}).")
            print(f"We have only {available_inventory}, but you requested {requested_quantity}.")
            print("Finalize canceled. Please adjust your cart.")
            return  # نهایی‌سازی متوقف می‌شود

    # اگر همهٔ اقلام موجود بود کم میکنیم
    print('Your shopping cart has been successfully finalized.')
    print('your shopping_cart : ')
    print('-'*18)
    print(f'|{"id":^5}|{"quantity":^10}|')
    print('-'*18)
    for product_code in shopping_cart:
        print(f'|{product_code:^5}|{shopping_cart[product_code]:^10}|')
        products[product_code]['inventory'] -= shopping_cart[product_code]
    print('-'*18)

    

#فاکتور
factor=dict()
#محاسبه فاکتور بر اساس محصولات داخل سبد خرید
def factor_calculation(products,factor,shopping_cart):
    factor.clear() #خالی کردن دیکشنری فاکتور برای محاسبه فاکتور جدید
    for product_id in shopping_cart:
        total=0
        total+=shopping_cart[product_id]*products[product_id]['price'] #محاسبه قیمت کل برای هر محصول
        factor.setdefault(product_id,{})
        factor[product_id]['name']=products[product_id]['name']
        factor[product_id]['quantity']=shopping_cart[product_id]
        factor[product_id]['Total price']=total
    return factor


#نمایش فاکتور نهایی به صورت جدولی با جمع کل
def show_factor(factor):
    print('-'*62)
    print(f'|{"row":^5}|{"id":^6}|{"name":^20}|{"quantity":^10}|{"Total price":^15}|')
    print('-'*62)
    count = 0
    for code in factor:
        count += 1
        print(f'|{count:^5}|{code:^6}|{factor[code]["name"]:^20}|{factor[code]["quantity"]:^10}|{factor[code]["Total price"]:^15}|')
    total=0
    for code in factor:
        total+=factor[code]['Total price']
    print('-'*62)
    print(f'|{"total":^5} {"":^6} {"":^20} {"":^10} {total:^15}|')
    print('-'*62)


#صدور فاکتور (ذخیره و چاپ فاکتور داخل فایل متنی)
def issue_factor(factor):
    try:
        with open('factor.txt','w') as f:
            f.write("-"*62+'\n')
            f.write(f'|{"row":^5}|{"id":^6}|{"name":^20}|{"quantity":^10}|{"Total price":^15}|'+'\n')
            f.write("-"*62+'\n')
            count = 0
            for code in factor:
                count += 1
                f.write(f'|{count:^5}|{code:^6}|{factor[code]["name"]:^20}|{factor[code]["quantity"]:^10}|{factor[code]["Total price"]:^15}|'+'\n')
            total=0
            for code in factor:
                total+=factor[code]['Total price']
            f.write("-"*62+'\n')
            f.write(f'|{"total":^5} {' ':^6} {' ':^20} {" ":^10} {total:^15}|'+'\n')
            f.write("-"*62+'\n')
    except:
        print("Error saving file")
     
        
#درباره ما
def about_us():
    print('Welcome to our world of tasty treats!')
    print('We specialize in offering a delicious collection of candies,') 
    print('chocolates, cookies, chips, biscuits, and fun food items — all in one place.')
    print('Our mission is simple: to make your moments sweeter and more enjoyable.')
    print('Each product is carefully selected to bring you great quality, trending goodies, and exciting flavors you will love.')
    print('Whether you are in the mood for something sweet, crunchy, sour, spicy,')
    print('or looking for your all-time favorite treats, we have got plenty of choices waiting for you.')
    print('Thank you for choosing us . we are here to fill your day with good vibes and delicious moments!')


#تماس با ما    
def call_us():
    print(f'our phone number:')
    print(f'02121234567')
    print(f'02112345678')
    print(f'02102102102')
    print(f'we have 24-hour support')


#راهنما استفاده  
def usage_guide():
    print('Usage guide')
    print('First, select one of the options.')
    print('1. see products')
    print('2. access to shopping cart')
    print('3. payment and display of purchase factor')
    print('4. calling to us')
    print('5. about us')
    print('7. exit')
    print('After selecting it, the related options will be displayed to you.')
    print('Please enter your input according to the description in parentheses.')
    print('If you select option one, you can view the products in tabular format.')
    print('If you choose option two, the following options will be displayed to you:')
    print('1. add product to your shopping cart')
    print('2. remove product from shopping cart ')    
    print('3. edit shopping cart')
    print('4. show shopping cart')
    print('5. finalize shopping cart')
    print('The third option only works if you have finalized your shopping cart,') 
    print('in which case the following options will be displayed to you:')
    print('1. show factor')
    print('2. issue factor')
    print('3. pay factor')
    print('By clicking option four, you can get our contact numbers ')
    print('and share your criticisms, suggestions, and problems you have encountered about the site with us.')
    print('Read about us by clicking option 5.')
    print('Exit the program by pressing option 7.')


#تعامل با کاربر
finalize=False  #برای نهایی بودن یا نبودن سبد خرید
print('***welcome to our store***')
while True: 
    print('please enter an option according to your needs')
    print('1. see products')
    print('2. access to shopping cart')
    print('3. payment and display of purchase factor')
    print('4. calling to us')
    print('5. about us')
    print('6. Usage guide')
    print('7. exit')

    option=input('please enter an option : ').strip()
    if option=='7':
        print('Thank you for using our store system! and we hope you will visit our store again')
        break
    
    elif option=='1':
        show_products(products)  
    elif option=='2':
        print('please enter an option :')
        print('1. add product to your shopping cart')
        print('2. remove product from shopping cart ')    
        print('3. edit shopping cart')
        print('4. show shopping cart')
        print('5. finalize shopping cart')
        
        sub_option=input('enter an option ').strip()
        
        if sub_option=='1':
            text=input('enter code and desired quantity (for example : 10 3 ):').strip()
            user_input_split=text.split()
            
            try:
                code=int(user_input_split[0])
                quantity=int(user_input_split[1])
            except:
                print('incorrect input (correct input => for example : 10 3 ) ')
            else:
                add_product_to_shopping_cart(products,code,quantity)
                
        elif sub_option=='2':
            if shopping_cart=={}:
                print('Shopping cart is empty.')
            else:
                try:
                    code=int(input('which product you will remove from your shopping cart (please enter code):').strip())
                except:
                    print('please enter code')
                else:
                    remove_product_from_shopping_cart(products,code)
                
            
        elif sub_option=='3':
            print('please choose code')
            if shopping_cart=={}:
                print('Shopping cart is empty.')
            else:
                print('with this option you can change quantity of selected products ')
                try:
                    product_code=int(input('which product will you change its quantity (please enter code) : ').strip())
                except:
                    print('invalid code (please enter a number)')
                else:
                    if product_code not in shopping_cart:
                        print('This product is not in your shopping cart.')
                    else:
                        editing=input('will you increase its quantity or decrease and how many? (for example:increase 2) : ').strip()
                        editing_list=editing.split()
                        if len(editing_list)<2:
                            print('incorrect input (correct input => for example: increase 2)')
                        else:
                            action=editing_list[0].lower()
                            try:
                                quantity_change=int(editing_list[1])
                            except:
                                print('incorrect quantity number')
                            else:
                                if action=='increase':
                                    edit_shopping_cart(products,product_code,increase_quantity=quantity_change)
                                    
                                elif action=='decrease':
                                    edit_shopping_cart(products,product_code,decrease_quantity=quantity_change)
                                    
                                else:
                                    print('unknown action, use increase or decrease')

        
        elif sub_option=='4':
            if shopping_cart=={}:
                print('Shopping cart is empty.')
            else:
                show_shopping_cart(shopping_cart)
                

        elif sub_option == '5':
            if shopping_cart == {}:
                print('Shopping cart is empty.')
            else:
                confirm_finalize = input('Are you sure you want to finalize your shopping cart? (yes or no): ').strip()
                if confirm_finalize.lower() == 'yes':
                    if finalize == True:
                        print('Your shopping cart has already been finalized successfully.')
                    if finalize == False:
                        finalize_shopping_cart(shopping_cart)
                        finalize = True
                      
                    print('now you can see and pay your factor ')
                    see_factor = input('do you want to see your factor? (yes or no): ').strip()
                    
                    if see_factor.lower() == 'yes':
                        new_factor = factor_calculation(products, factor, shopping_cart)
                        show_factor(new_factor)
                        pay_now = input('do you want to pay your factor? (yes or no): ').strip()
                        
                        if pay_now.lower() == 'yes':
                            print('pay factor :')
                            cart_number = input('Enter your card number (16 digits): ').strip()
                            if cart_number.isdigit() and len(cart_number) == 16:
                                cvv2 = input('please enter cvv2 of your cart number :').strip()
                                if cvv2.isdigit() and (len(cvv2) == 3 or len(cvv2) == 4):
                                    print('thats right, now please take this captcha test.')
                                    for i in range(3):
                                        n1 = random.randint(10,99)
                                        n2 = random.randint(10,99)
                                        try:
                                            answer = int(input(f'answer {n1}+{n2}=?: ').strip())
                                        except:
                                            print('You must enter a number')
                                            continue
                                        if answer == n1 + n2:
                                            print('correct')
                                            print('Your payment was successful.')
                                            shopping_cart.clear()
                                            finalize = False
                                            print('Thank you for your purchase')
                                            break
                                        else:
                                            print('wrong answer')
                                    else:
                                        print('access denied')
                                else:
                                    print('incorrect cvv2')
                            else:
                                print('incorrect cart number')
                        else:
                            print('Please make your payment whenever you wish.')
                    else:
                        print('ok, you can see your factor whenever you wish.')
                        
                elif confirm_finalize.lower() == 'no':
                    print("Okay, once you're sure, we're ready to finalize your shopping cart.")
                else:
                    print('invalid input (please type yes or no)')

        
        else:
            print('please enter option correctly')
    
    elif option=='4':
        call_us()
        
    elif option=='5':
        about_us()
        
        
    elif option=='3':
        if shopping_cart == {}:
                print('Shopping cart is empty and you can not access to factor .')
        else:
            if finalize==True:
                print('please enter an option : ')
                print('1. show factor')
                print('2. issue factor')
                print('3. pay factor')
                sub_option=input('enter an option : ').strip()
                if sub_option=='1':
                    new_factor=factor_calculation(products,factor,shopping_cart)
                    show_factor(new_factor)
                elif sub_option=='2':
                    new_factor=factor_calculation(products,factor,shopping_cart)
                    issue_factor(new_factor)
                    print('Your factor has been issued successfully.')
                elif sub_option=='3':
                    print('pay factor : ')
                    cart_number=input('Enter your card number (16 digits).')
                    if cart_number.isdigit() and len(cart_number)==16:
                        cvv2=input('please enter cvv2 of your cart number :')
                        if cvv2.isdigit() and (len(cvv2)==3 or len(cvv2)==4):
                            print('thats right, now please take this captcha test.')
                            for i in range(3):
                                n1=random.randint(10,99)
                                n2=random.randint(10,99)
                                try:
                                    answer=int(input(f'answer {n1}+{n2}=?: '))
                                except:
                                    print('You must enter a number')
                                    continue
                                if answer==n1+n2:
                                    print('correct')
                                    print('Your payment was successful.')
                                    shopping_cart.clear()
                                    finalize=False
                                    print('Thank you for your purchase')
                                    break
                                else:
                                    print('wrong answer')
                            else:
                                print('access denied. Please try payment again later.')
                        else:
                            print('incorrect cvv2')
                    else:
                        print('incorrect cart number')
                else:
                    print('Please enter option correctly.')
            
                        
            elif finalize==False:
                print('please finalize your shopping cart and then use this option')
            
    elif option=='6':
        usage_guide()
    else:
        print('please enter option correctly')
                    
                    

        
    
            
    
    
    
            

            
            
            
            
    
                
            
                
        
        
        
        
    
            