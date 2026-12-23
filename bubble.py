def bubblesort(arr): #[5 3 8 1]--array
                     # 0 1 2 3--indexes
    n = len(arr) #n=4
    
    for i in range(n): #i=4-->0,1,2,3
        for j in range(0, n-i-1): #4-2-1=1--->range(0,1)--0
            if arr[j]>arr[j+1]: 
                arr[j], arr[j+1] = arr[j+1], arr[j] #1st:[1 3 5 8]
                
                    

    return arr
        
arr = list(map(int,input().split()))
print(bubblesort(arr))
