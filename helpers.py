def get_input(prompt):
    while True:
        user_input = input(prompt).strip()
        if user_input:
          break
    return user_input