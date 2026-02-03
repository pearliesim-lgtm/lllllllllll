def match(words):
    count=0
    list1=[]
    for x in words:
        if x[0]==x[-1]:
            count+=1
            list1.append(x)
    print("word matching are:",list1)
    return count
    
word=["aba","abc","xyz","121","456787654","madam","hello","civics"]
print("total words matching are:",match(word))