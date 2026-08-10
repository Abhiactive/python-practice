def unique_words(s):
    list1 = s.lower().split()
    set1 = set(list1)

    return len(set1)
    # dist={}

    # for words in list1:
    #     if words in dist:
    #         dist[words] = dist[words]+1
    #     else:
    #         dist[words] = 1
    
    # return len(dist)

if __name__ == "__main__":

    s = "Python is great and python is fun"

    n = unique_words(s)
    print(n)