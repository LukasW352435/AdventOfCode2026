input = "Day_02_Input.txt"
#input = "Example.txt"
with open(input,"r") as file:
  x = "roygbv"
  c = file.read()

  order = "rvbgyo"
  
  sorted_s = ''.join(sorted(c, key=lambda x: order.index(x)))
  #print(sorted_s)
  c= sorted_s
  
  counter = 0
  i=0
  sum=0

  for p in c:
    
    while True:
      i+=1
      counter+=1
      if p== x[i%len(x)]:
        break
      
    sum+=counter
    counter=0
    
    #print(p +" " +str(sum))
  print(sum)
    
