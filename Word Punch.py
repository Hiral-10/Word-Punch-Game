
# import random module
import random
try:
    import mysql.connector as s
except ImportError:
    print("Error: mysql-connector-python is not installed. Install it using: pip install mysql-connector-python")
    s = None
def add(p1id, p2id, p1name,p2name,pp1,pp2):
   mycon=s.connect(host="localhost",user="root",passwd="hiral",database="hiral")
   cursor=mycon.cursor()
   cursor.execute("insert into jumble values({},{},'{}','{}',{},{})".format(p1id, p2id, p1name,p2name,pp1,pp2))
   mycon.commit()
   mycon.close()

def display():
   
   import mysql.connector as s
   mycon=s.connect(host="localhost",user="root",passwd="hiral",database="hiral")
   cursor=mycon.cursor()
   cursor.execute("select* from jumble;")
   x=cursor.fetchall()
   for i in x:
      print(i)
   mycon.commit()
   mycon.close()
   print()
   print("------------------------------------------------")

def update():
   global s
   mycon=s.connect(host="localhost",user="root",passwd="hiral",database="hiral")
   cursor=mycon.cursor()
   print("1.UPDATE PLAYER ID\n2.UPDATE PLAYER NAME \n3.UPDATE PLAYER SCORE\n")
   c=int(input("enter choice for update:"))
   n1=int(input("Enter the ID you want to update for P1"))
   n2=int(input("Enter the ID you want to update for P2"))
   cursor.execute("select P1id,P2id from jumble;")
   x=cursor.fetchall()
   for i in x:
      
      if n1==i[0] and n2==i[1]:
         if c==1:
            a=int(input("ENTER NEW ID FOR P1"))
            s="update jumble set P1id=%d where P1id=%d" %(a,n1)
            cursor.execute(s)
         
            b=int(input("ENTER NEW ID FOR P2"))
            t="update jumble set P2id=%d where P2id=%d" %(b,n2)
            cursor.execute(t)
            mycon.commit()
            mycon.close()
            print("------RECORD UPDATED SUCESSFULLY!------")
            print()
            
         if c==2:
            name1=input("ENTER NEW USERNAME FOR P1")
            s="update jumble set P1_name='%s' where P1id=%d" %(name1,n1)
            cursor.execute(s)
      
            name2=input("ENTER NEW USERNAME FOR P2")
            t="update jumble set P2_name='%s' where P2id=%d" %(name2,n2)
            cursor.execute(t)
            mycon.commit()
            mycon.close()
            print("------RECORD UPDATED SUCESSFULLY!------")
            print()
            
         if c==3:
            a=int(input("ENTER NEW SCORE FOR P1"))
            s="update jumble set P1_Points=%d where P1id='%s'" %(a,n1)
            cursor.execute(s)
      
            b=int(input("ENTER NEW SCORE FOR P2"))
            t="update jumble set P2_Points=%d where P2id='%s'" %(b,n2)
            cursor.execute(t)
            mycon.commit()
            mycon.close()
            print("------RECORD UPDATED SUCESSFULLY!------")
            print()
         break
   else:
      print("no id exists")



def delete():
   global s
   mycon=s.connect(host="localhost",user="root",passwd="hiral",database="hiral")
   cursor=mycon.cursor()
   n1=int(input("ENTER ID FOR P1"))
   n2=int(input("ENTER ID FOR P2"))

   cursor.execute("select P1id,P2id from jumble;")
   x=cursor.fetchall()
   for i in x:
      
      if n1==i[0] and n2==i[1]:
         s1="delete from jumble where P1id=%d" %(n1,)
         cursor.execute(s1)
         t="delete from jumble where P2id=%d" %(n2,)
         cursor.execute(t)
         print("------RECORD DELETED SUCESSFULLY------")
         print()
         break
   else:
      print('ni made')
      
   mycon.commit()
   mycon.close()
   
   print("-------------------------------------------------")
      
     

   
# function for choosing random word.
def choose():
   # list of word
   global h
   words = ['programming','parameter', 'condition', "dictionary","immutable","readline","aggregate","topology",'switching','transmission','reliability','bluetooth','scripting','cyberethics','technology','malicious']
   easy=['void','mouse','file', 'computer', 'library','science','fruitful','reader','boolean', 'select', 'delimeter',"null","modify","table",'scope','tuple','network','syntax','database','update','print']
   if h=="hard":
      pick=random.choice(words)
   
   else:
      pick=random.choice(easy)
   return pick
   

	
   



# Function for shuffling the

def jumble(word):
	# sample() method shuffling the characters of the word
	random_word = random.sample(word, len(word))

	# join() method join the elements
	# of the iterator(e.g. list) with particular character
	
	jumbled = ''.join(random_word)
	return jumbled

	

   	


# Function for showing final score.
def thank(p1n, p2n, p1, p2):
   
	print()
	print(p1n, 'YOUR SCORE IS:', p1)
	print(p2n, 'YOUR SCORE IS:', p2)
	print()

	# check_win() function calling
	check_win(p1n, p2n, p1, p2)

	print('THANKS FOR PLAYING ^_^')


# Function for declaring winner
def check_win(player1, player2, p1score, p2score):
	if p1score > p2score:
		print("WINNER IS:", player1)
	elif p2score > p1score:
		print("WINNER IS:", player2)
	else:
		print("IT'S A DRAW... WELL PLAYED GUYS!")


   
   # Function for playing the game.
def play():
   # enter player1 and player2 name
        
	p1name = input("Player 1, ENTER YOUR NAME:")
	p1id=input("ENTER YOUR ID")
	print()
	
           
	
	p2name = input("Player 2, ENTER YOUR NAME: ")
	p2id=input("ENTER YOUR ID")
	print("-----------------------------------")
      
	
	


	

	# variable for counting score.
	pp1 = 0
	pp2 = 0

	# variable for counting turn
	turn = 0

	# keep looping
	while True:

		# choose() function calling
                                            
                                               
		picked_word = choose()

		# jumble() function calling
		qn = jumble(picked_word)
		print("WORD FOR YOU IS:", qn)

		# checking turn is odd or even
		if turn % 2 == 0:

			# if turn no. is even
			# player1 turn
			print(p1name,"It's your turn")

			ans = input("WHAT'S IN YOUR MIND??")
			print()

			# checking ans is equal to picked_word or not
			if ans == picked_word:

				# incremented by 1
				pp1 += 1

				print('YOUR SCORE IS:', pp1)
				print("-----------------------------------")
				turn +=1

			else:
				print("OOPS! BETTER LUCK NEXT TIME")
				print()

				# player 2 turn
				print(p2name,"It's your turn")

				ans = input("WHAT'S IN YOUR MIND??")
				print()

				if ans == picked_word:
					pp2 += 1
					print("YOUR SCORE IS:", pp2)
					print("-----------------------------------")

				else:
					print("BETTER LUCK NEXT TIME...THE CORRECT WODRD IS:", picked_word)
					print()

				c = int(input("ENTER 1 TO CONTINUE AND 0 TO QUIT:"))
				print("-----------------------------------")

				# checking the c is equal to 0 or not
				# if c is equal to 0 then break out
				# of the while loop o/w keep looping.
				if c == 0:
					# thank() function calling
					thank(p1name, p2name, pp1, pp2)
					break

		else:

			# if turn no. is odd
			# player2 turn
			print(p2name,"It's your turn")
			ans = input("WHAT'S IN YOUR MIND")
			print()

			if ans == picked_word:
				pp2 += 1
				print("YOUR SCORE IS:", pp2)
				turn += 1
				print("--------------------------------")

			else:
				print("OOPS! BETTER LUCK NEXT TIME:")
				print()
				print(p1name,"It's your turn")
				ans = input("WHAT'S IN YOUR MIND?")

				if ans == picked_word:
					pp1 += 1
					print("YOUR SCORE IS:", pp1)

				else:
					print("BETTER LUCK NEXT TIME...THE CORRECT WODRD IS:", picked_word)
					print()

					c = int(input("ENTER 1 TO CONTINUE AND 0 TO QUIT:"))
					print("-----------------------------------")

					if c == 0:
						# thank() function calling
						thank(p1name, p2name, pp1, pp2)
						break

			c = int(input("ENTER 1 TO CONTINUE AND 0 TO QUIT:"))
			print("-----------------------------------")
			if c == 0:
				# thank() function calling
				thank(p1name, p2name, pp1, pp2)
				break
	add(p1id, p2id, p1name,p2name,pp1,pp2)
      
	
	
           


def admin():
   print("1.DISPLAY ALL RECORDS")
   print("2.DELETE SCORES")
   print("3.UPADTE DETAILS")
   x=int(input("ENTER YOUR CHOICE(1/2/3):"))
   if x==1:
      display()
      admin()
   if x==2:
      delete()
      admin()
   if x==3:
      update()
      admin()
def player():
   if z==2:
      display()
      player()


print(">>>>>>>>>>>WELCOME TO WORD PUNCH<<<<<<<<<<")
print()
print("1.ADMIN")
print("2.PLAYER")
y=int(input("ENTER YOUR CHOICE(1/2):"))
print()
if y==1:
   admin()
if y==2:
   
   print("1.PLAY GAME")
   print("2.DISPLAY SCORES")
   z=int(input("ENTER YOUR CHOICE(1/2)"))
   print()
   if z==1:
      print("1.HARD LEVEL")
      print("2.EASY LEVEL")
      h=input("ENETR THE LEVEL YOU WANT TO PLAY(hard/easy)")
      print()
      print("-----------------------------------")
      if h=="hard":
         h="hard"
         play()
      else:
         h=2
         play()
   if z==2:
      display()
      


	


#https://www.geeksforgeeks.org/python-program-to-implement-jumbled-word-game/
