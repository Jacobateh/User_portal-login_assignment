user_db = []
user = {"username": "jay", "password": 1234, "balance": 2000, "is_verified": True}



user_db.append(user)
print("""
-----------------------------
Login register Portal
_____________________________
commands 
enter 'login' to login
enter 'register' to register
____________________________
""")


command = input()
if command == "login":
	user_name = input("enter user name: ").lower()
	if user_name in user["username"]:
		password = int(input("enter password: "))	
		if password == user["password"]:
			print("login successful")
			print(user)
			
		else:
			print("password does not match")
	else:
		print("user name does not exist")
elif command == "register":
	user = {}
	user_name = input("enter new username: " )
	if user_name not in user:
		password = (input("enter new password: "))
		balance = float(input("enter balance: "))
		user.update({"username": user_name})
		user.update({"password": password})
		user.update({"balance" : balance})
		user.update({"is_verified": False})
		print("user created successfully") 
		print(user)
		user_verify= input("Do you wish to verify? yes or no 1500")
		if user_verify == "yes":
			verification_amount = 1500
			if user["balance"] >= verification_amount:
				user["balance"] -= verification_amount
				user["is_verified"] = True
				print("Verification updated successfully")
			else:
				print("insufficient funds:", user["balance"])
				print(f"verification costs:", verification_amount)
		elif user_verify == "no":
			pass
		else:
			print("invalid command")
		print("login successful")
		print(user)
		user_db.append(user)
		print(user_db)
	else:
		print("user already exist! register with a unique username")


else: 
	print("invalid command")

