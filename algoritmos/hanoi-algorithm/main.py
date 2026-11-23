
def hanoi_solver(n):
    torres = {
        "A": [],
        "B": [],
        "C": []
    }
    torres['A'] = list(range(1,n+1))[::-1]
    
    
    passos = f"{torres['A']} {torres['B']} {torres['C']}"
    
               
    def hanoi_movement(n, a='A', b="B", c='C'):
        if n == 1:    
            torres[c].append(torres[a].pop())
            
            nonlocal passos
            passos += f"\n{torres['A']} {torres['B']} {torres['C']}"
            return 
       

        hanoi_movement(n-1, a, c, b)
        torres[c].append(torres[a].pop())
        
        passos += f"\n{torres['A']} {torres['B']} {torres['C']}"
        hanoi_movement(n-1, b, a, c)

    hanoi_movement(n)

    return passos