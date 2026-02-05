import pymysql
db = pymysql.connect(host='localhost', user='root', password='12345', database='qutions') ##(it used the establish the connection with mysql server)
cr =db.cursor() ##(exicute karta he sql query and fetch karta he result ko)

def signup():
    nm=input('Enter your name:')
    gm=input('enter your gmail:')
    ps=input('enter your password:')
    id=input('enter your id:')
    query='insert into user(name,gmail,password,id) values ("%s","%s","%s","%s")'%(nm,gm,ps,id)
    cr.execute(query)
    db.commit()
    print('data inserted successfully')

def login():
    nm=input('Enter your name:')   
    ps=input('Enter your password:') 
    query='select password,name from user where name="%s"'%(nm)
    cr.execute(query)
    result= cr.fetchone()
    print(result)
    if result[0]==ps:
        print('login done')
        c=int(input('press 1 for beginner quiz, press 2 for intermidiat quiz, press 3 for experience quiz: '))
        if c==1:
            beginner()
        elif c==2:
            intermidiat()
        elif c==3:
            experience()
        else:
            print('invalid choice')

    else:
        print('invalid password:')    

def beginner():
##data fatch karna
        query='select qution,option1,option2,option3,option4,answer from beginner'
        cr.execute(query)
        result = cr.fetchall()
        Name=input('enter your name:')
        print('welcome to the quiz,', Name)
        count=0
        for q in result:
            print('\n qution:',q[0])
            print('a:',q[1])
            print('b:',q[2])
            print('c:',q[3])
            print('d:',q[4])
            ans=input('enter your answer(a,b,c,d:)')
            if ans==q[5] or ans.lower()==q[5]:
                count+=1
        print(count,'/5')        
        parcentage=(count/len(result))*100    
        print(parcentage,'%')
        
        if parcentage>=33 and parcentage<45:
            print('you passed in 3rd div', Name)

        elif parcentage>45 and parcentage<60:
            print('you passed in 2nd div', Name)

        elif parcentage>=60:
            print('you passed in 1st div', Name)        

def intermidiat():  
        query='select qution,option1,option2,option3,option4,answer from intermidiat'
        cr.execute(query)
        result = cr.fetchall()
        Name=input('enter your name:')
        print('welcome to the quiz,', Name)
        count=0
        for q in result:
            print('\n qution:',q[0])
            print('a:',q[1])
            print('b:',q[2])
            print('c:',q[3])
            print('d:',q[4])
            ans=input('enter your answer(a,b,c,d:)')
            if ans==q[5] or ans.lower()==q[5]:
                count+=1              
        print(count,'/5')        
        parcentage=(count/len(result))*100    
        print(parcentage,'%')
        
        if parcentage>=33 and parcentage<45:
            print('you passed in 3rd div', Name)

        elif parcentage>45 and parcentage<60:
            print('you passed in 2nd div', Name)

        elif parcentage>=60:
            print('you passed in 1st div', Name) 
def experience():
        query='select qution,option1,option2,option3,option4,answer from experience'
        cr.execute(query)
        result = cr.fetchall()
        Name=input('enter your name:')
        print('welcome to the quiz,', Name)
        count=0
        for q in result:
            print('\n qution:',q[0])
            print('a:',q[1])
            print('b:',q[2])
            print('c:',q[3])
            print('d:',q[4])
            ans=input('enter your answer(a,b,c,d:)')
            if ans==q[5] or ans.lower()==q[5]:
                count+=1  
        print(count,'/5')        
        parcentage=(count/len(result))*100    
        print(parcentage,'%')
        
        if parcentage>=33 and parcentage<45:
            print('you passed in 3rd div', Name)

        elif parcentage>45 and parcentage<60:
            print('you passed in 2nd div', Name)

        elif parcentage>=60:
            print('you passed in 1st div', Name)
while True:
        print('press 1 for singup')
        print('press 2 for login')
        print('press 3 for exit')
        choice=int(input('enter your choice: '))
        if choice==1:
            signup()

        elif choice==2: 
            login() 

        elif choice==3:
            break    

        else:
            print('invalid choice')   
    


# import pymysql
# from colorama import Fore, Style, init
# init(autoreset=True)

# # Database connection
# db = pymysql.connect(host='localhost', user='root', password='12345', database='qutions')
# cr = db.cursor()

# # Signup function
# def signup():
#     print(Fore.CYAN + "\n--- SIGN UP ---")
#     nm = input("Enter your name: ")
#     gm = input("Enter your Gmail: ")
#     ps = input("Enter your password: ")
#     user_id = input("Enter your ID: ")
    
#     query = 'INSERT INTO user (name, gmail, password, id) VALUES (%s, %s, %s, %s)'
#     cr.execute(query, (nm, gm, ps, user_id))
#     db.commit()
#     print(Fore.GREEN + "✅ Data inserted successfully!\n")

# # Login function
# def login():
#     print(Fore.CYAN + "\n--- LOGIN ---")
#     nm = input("Enter your name: ")
#     ps = input("Enter your password: ")
    
#     query = 'SELECT password FROM user WHERE name=%s'
#     cr.execute(query, (nm,))
#     result = cr.fetchone()
    
#     if result and result[0] == ps:
#         print(Fore.GREEN + "✅ Login successful!\n")
#         level_choice(nm)
#     else:
#         print(Fore.RED + "❌ Invalid name or password.\n")

# # Quiz function (common for all levels)
# def quiz(level_table, player_name):
#     query = f"SELECT qution, option1, option2, option3, option4, answer FROM {level_table}"
#     cr.execute(query)
#     result = cr.fetchall()

#     print(Fore.YELLOW + f"\nWelcome to the {level_table.capitalize()} quiz, {player_name}!\n")
#     count = 0
    
#     for idx, q in enumerate(result, start=1):
#         print(Fore.CYAN + f"Q{idx}: {q[0]}")
#         print(f"a: {q[1]}\nb: {q[2]}\nc: {q[3]}\nd: {q[4]}")
#         ans = input("Enter your answer (a/b/c/d): ").lower()
        
#         if ans == q[5].lower():
#             count += 1
#             print(Fore.GREEN + "✅ Correct!\n")
#         else:
#             print(Fore.RED + f"❌ Wrong! Correct answer: {q[5]}\n")

#     # Score calculation
#     percentage = (count / len(result)) * 100
#     print(Fore.MAGENTA + f"Your Score: {count}/{len(result)} ({percentage:.2f}%)")

#     # Division result
#     if 33 <= percentage < 45:
#         print(Fore.YELLOW + f"You passed in 3rd division, {player_name}.")
#     elif 45 <= percentage < 60:
#         print(Fore.YELLOW + f"You passed in 2nd division, {player_name}.")
#     elif percentage >= 60:
#         print(Fore.GREEN + f"You passed in 1st division, {player_name}.")
#     else:
#         print(Fore.RED + f"Sorry {player_name}, you failed.")

# # Level choice
# def level_choice(name):
#     print("\n1. Beginner Quiz\n2. Intermediate Quiz\n3. Experience Quiz")
#     choice = input("Choose quiz level (1-3): ")
#     if choice == "1":
#         quiz("beginner", name)
#     elif choice == "2":
#         quiz("intermidiat", name)
#     elif choice == "3":
#         quiz("experience", name)
#     else:
#         print(Fore.RED + "Invalid choice.")

# # Main program loop
# while True:
#     print(Fore.CYAN + "\n--- QUIZ APP MENU ---")
#     print("1. Sign Up")
#     print("2. Login")
#     print("3. Exit")
#     choice = input("Enter your choice: ")

#     if choice == "1":
#         signup()
#     elif choice == "2":
#         login()
#     elif choice == "3":
#         print(Fore.YELLOW + "Exiting... Goodbye!")
#         break
#     else:
#         print(Fore.RED + "Invalid choice, try again.")


# print(Fore.GREEN + "✅ Login successful!\n")
# print(Fore.YELLOW +' login done ')