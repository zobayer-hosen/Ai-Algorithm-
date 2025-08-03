def search(arr,N,x):
   
   for i in range(0,N):
      if(arr[i] ==x):
         return i
   return -1

if __name__ == "__main__":
   arr =[2,3,4,5,6]
   x= 5
   N = len(arr)

   result = search(arr,N,x)
   if(result == -1):
      print("Element is not pres")
   else:
      print("Element is present at index",result)

   