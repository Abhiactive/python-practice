def ipl_c(ipl, s):
    new_list =[]

    for i in range(len(ipl)):
        if ipl[i] == s:
            new_list = ipl[i:]
    
    return new_list


if __name__ == '__main__':
    ipl = ['CSK','MI','KKR','LSG','PBKS']
    s= 'KKR'

    result = ipl_c(ipl,s)
    print(result)