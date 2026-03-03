import random

#len() lisame listi uusi tooteid
""" shopping_list.append("cgeese")"""

#extend()mitu korraga lisada
"""shopping_list.extend(["flour", "sugar", "baking powder"])"""

#remove()listist eemaladamine
"""shopping_list.remove("cheese")"""

"""for item in shopping_list.copy():
   if item == "cheese":
      shopping_list.remove(item)"""

#count()
""" n = shopping_list.count("cheese")
print(f"There are {n} cheese items on the list")"""

#index()
"""apple_index = shopping_list.index("apples")
shopping_list[apple_index] = "bananas" """


"""
print("We have {len(shopping_list)} items on the lists.")"""

#sort(

"""print(shopping_list)
shopping_list.sort(reverse=True)
print(shopping_list)"""

#reverse()

"""print (shopping_list)
shopping_list.reverse()
print(shopping_list)"""
# found = "Milk" in shopping_list

"""for item in shopping_list:
   if item == "soya milk":
       found = True
       break"""

"""if found:
    print("Milk is already on the list.")
else:
    print("There is no milk on the list.")"""

"""print(f"you can find apples at {apple_index})"""

"""shopping_list[1] = "bananas"
print(shopping_list[1])"""

"""for item in shopping_list:
   print(item) """

#random
shopping_list =["cheese", "apples", "bread", "milk", "chees", "eggs", "butter", "cheese"]

random_item = random.choice(shopping_list)

print(random_item)
