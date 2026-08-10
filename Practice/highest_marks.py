def highest_marks(dist):
    result = []

    for key in dist:
        if len(result) == 0:
            result.append(key)
        else:
            if dist[key] > dist[result[0]]:
                result = [key]
            elif dist[key] == dist[result[0]]:
                result.append(key)
        
    
    return result

if __name__ == "__main__":

    dist = {'Ankit': 88, 'Soham': 88, 'Shivansh': 92, 'Riya': 92, }

    n = highest_marks(dist)
    print(n)