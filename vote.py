from collections import Counter
def vote(votes):
    if not votes:
        return None
    counter = Counter(votes)
    return max(counter, key=counter.get)
if __name__ == '__main__':
    print(vote([1,1,1,2,3]))
    print(vote([1,2,3,2,2]))
