def binary_search(arr, target):
    left = 0#[1,4,6,8,9]--array
            # 0 1 2 3 4--indexes
    right = len(arr) - 1 #len(arr)=5-->right=4 #2nd iteration: left=3,right=4 so 3<=4 .hence true.move to next line
    while left <= right: #1st iteration: left=0,right=4 so 0<=4 .hence true.move to next line #2nd iteration: left=3,right=4 so 3<=4 .hence true.move to next line
        mid = (left + right) // 2 #1st iteration: mid=(0+4)//2=2 #2nd iteration: mid=(3+4)//2=3
        if arr[mid] == target: #1st iteration: 2==8 ,not correct skip to elif #2nd iteration: 8==8 ,correct so return the mid index i.e 3
            return mid
        elif arr[mid] < target:#1st ieration:2<8,true, so do left=mid+1, left=2+1=3
            left = mid + 1
        else:
            right = mid - 1
    return -1
arr = list(map(int, input().split()))
target = int(input())
result = binary_search(arr, target)
print(result)  

def binary_search(arr, target):
    left = 0 #[2,5,8,12,15,19,24]--array
            #  0 1 2 3  4   5  6--indexes    
    right = len(arr) - 1 #right=6 #2nd iteration:right=5 #3rd iteration:right=4
    while left <= right:#1st iteration;0<=6,true #2nd iteration: left=4,right=6 so 4<=6,true #3rd iteration: left=4,right=5 so 4<=5,true
        mid = (left + right) // 2 #1st iteration: mid=(0+6)//2=3 #2nd iteration: mid=(4+6)//2=5 #3rd iteration: mid=(4+5)//2=4
        if arr[mid] == target: #1st itearation: 12==15,false,skip to elif #2nd iteration: 19==15,false,skip to elif #3rd iteration: 15==15,true,so return the mid index i.e 4
            return mid
        elif arr[mid] < target: #1st iteration: 12<15,true, so do left=mid+1, left=3+1=4 #2nd iteration: 19<15,false,skip to else
            left = mid + 1
        else:
            right = mid - 1 #2nd iteration: right=mid-1, right=5-1=4
    return -1
arr = list(map(int, input().split()))
target = int(input())
result = binary_search(arr, target)
print(result)



