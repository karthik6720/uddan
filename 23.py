correct_pin = "7981"
simulated_pin = ["1234", "0000", "7981"]

max_attempts = 3
attempt_index = 0
authenticated = False

while attempt_index < max_attempts:
    entered_pin = simulated_pin[attempt_index]
    attempt_number = attempt_index + 1

    if not entered_pin.isdigit():
        print(f"Attempt {attempt_number}: Invalid PIN format.")
        attempt_index += 1
        continue
    
    if entered_pin == correct_pin:
        print(f"Attempt {attempt_number}: PIN accepted.")
        authenticated = True
        break
    else:
        remaining_attempts = max_attempts - attempt_index
        print(f"Attempt {attempt_number}: Incorrect PIN. Remaining attempts: {remaining_attempts}")
        attempt_index += 1
    if not authenticated:
        print("Maximum attempts reached. Access denied.")