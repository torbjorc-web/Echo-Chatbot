# Task 1: Print a greeting message welcoming the user to the chatbot
print("Hello! Welcome to my first chatbot, Echo Chatbot!")

# Task 2: Explain what the user can expect - the chatbot will repeat what they say
print("The chatbot will echo back whatever you say!")

# Task 4: Prompt user to enter something and assign to variable 'stuff_to_echo'
stuff_to_echo = input("Enter something for me to repeat: ")

# Handle empty input - show friendly message instead of echoing nothing
if stuff_to_echo.strip() == "":
    stuff_to_echo = "(no input)"

# Task 6: Print "You said: " followed by user input using string concatenation
print("You said: " + stuff_to_echo)
