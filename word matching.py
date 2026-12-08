def match_words(words):
    ctr=0
    lst=[]
    for i in words:
        if len(words)>1 and words[0]==words[-1]:
            ctr+=1
            lst.append(i)
    print(lst)
    return ctr
count=match_words(["abc","cfc",1221])
print(count)
