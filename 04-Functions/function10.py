def hidden_password(secret):
    masked = secret[0] + ""
    for char in secret[1:]:
        masked += '*'        
    return masked 


print(hidden_password("Hello"))
