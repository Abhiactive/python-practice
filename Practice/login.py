def login(username, password):
    user = 'admin'
    pwd = '1234'
    if user == username and pwd == password:
        return "Login successful"
    else:
        return "Invalid credentials"
    

if __name__ == "__main__":
    username = input("Enter Username: ")
    password = input("Enter Password: ")

    login_attempt = login(username, password)
    print(login_attempt)