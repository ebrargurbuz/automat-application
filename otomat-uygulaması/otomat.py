drinks = {
   "Water":2,
   "Coffee":4,
   "Tea":3,
   "Orange Juice":3,
   "Lemonade":4
}
choice = 1
login = 0

while True:
   try:
      login = int(input("\nAdmin -> 1\nUser -> 2\nExit -> 3\nChoose: "))
   except ValueError:
      print("Please enter a valid number!")
      continue

   password = input("Enter admin password: ")
   if password != "1234":
      print("Wrong password!")
      break
   
   while login == 1:
      choice = int(input("Add Product -> 1\nDelete Product -> 2\nUpdate Product -> 3\nQuit -> 4"))
      if choice == 1:
         new_product = input("Enter the new product:\n").title()
   
         if new_product not in drinks:
            try:
                  new_price = float(input(f"Enter the price of {new_product}:\n"))
                  drinks[new_product] = new_price
                  print(f"{new_product} added with price {new_price}$")
            except ValueError:
                  print("Price must be a number!")
         else:
            print("This drink on in menu!")
            
      elif choice == 2:
         delete_product = input("Enter the product to delete:\n").title()
         if delete_product in drinks:
            del drinks[delete_product]
            print(f"{delete_product} deleted from the menu.")
         else:
            print(f"{delete_product} is not on the menu!")
      
      elif choice == 3:
         update_product = input("Enter the product to update:\n").title()
         if update_product in drinks:
            try:
                  new_price = float(input(f"Enter the new price for {update_product}:\n"))
                  drinks[update_product] = new_price
                  print(f"{update_product} updated to {new_price}$")
            except ValueError:
                  print("Price must be a number!")
                  
         else:
            print(f"{update_product} is not on the menu!")
      
      elif choice == 4:
         print("Goodbye Admin!")
         login = 0
         break  

      else:
         print("Invalid Choice!")
         
         
         

   while login == 2:
      print("\n--- MENU ---")
      for drink, price in drinks.items():
         print(f"-{drink}:{price}$")

      choice = input("Choose a drink:(or type 'exit' to quit)\n").title()
      if choice == "Exit":
         print("Goodbye!")
         login = 0
         break
      
      if choice not in drinks:
         print("This drink is not on the menu!")
         
      else:
         price = drinks[choice]
         try:
            payment = float(input(f"{choice} is {price}$\nMake Payment:\n"))
            if payment < price:
               print("Not enough Money!")
            else:
               print(f"Enjoy your {choice}!")
               change = payment - price
               if change > 0:
                  print(f"Here is your change: {change}$")
         except ValueError:
                print("Payment must be a number!")   
                
   if login == 3:
        print("Exiting program. Goodbye!")
        break


   

