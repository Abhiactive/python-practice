def mask_email(s):
    email_split = s.split('@')
    domain_name = email_split[0]
    new_domain_name =''

    for i in range(len(domain_name)):
        if i == 0 or i== len(domain_name)-1:
            new_domain_name = new_domain_name+domain_name[i]
        else:
            new_domain_name = new_domain_name+ '*'
    return new_domain_name+'@'+email_split[1]

if __name__ == '__main__':
    s = input("Enter your email: ")
    result = mask_email(s)
    print(result)
