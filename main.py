def iteration_1(a, b): 
    return a * b 

def iteration_N(a, b):   
    global iterations 
    iterations = 0
    number = 0 
    for i in range(a): 
        number += b 
        iterations += 1 

    return number  

while True:
  a_input = int(input("Enter 'a' for a*b:"))
  b_input = int(input("Enter 'b' for a*b:"))
  print("1 Iteration: ", iteration_1(a_input, b_input)) 
  print("N Iteration: 8", iteration_N(a_input, b_input))  
  print("Fun fact the number of iterations that N iteration took is:", iterations)
       

  continue_input = input("Do you want to continue? (yes/no):").lower() 
  if continue_input == 'yes':
    continue 
  else:  
    print("Exiting the program.")
    break  

