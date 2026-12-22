def solution(files):
    
    file_list = []
    
    for f in files:
        for i in range(l := len(f)):
            if f[i].isdigit():  # 숫자라면
                h = f[:i]  # HEAD
                break
        for j in range(i, l):
            if (j == l-1 and f[j].isdigit()):  # 끝이 숫자라면
                n = f[i:l]  # NUMBER
                t = ""  # TAIL
                break
            if not f[j].isdigit():  # 숫자가 아니라면
                n = f[i:j]  # NUMBER
                t = f[j:]  # TAIL
                break
                
        file_list.append((h, n, t))  # HEAD, NUMBER, TAIL 저장 
    
    file_list.sort(key=lambda x: (x[0].upper(), int(x[1])))
    
    answer = []
    
    for w in file_list:
        answer.append(''.join(w))
    
    return answer  