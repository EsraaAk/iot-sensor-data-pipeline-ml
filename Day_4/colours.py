Colours= ["red","blue","yellow","green","orange",
          "purple","pink","brown","black","white","grey"]

answer=[]
for item in Colours :
    if len(item)>5:
     answer.append(item)
   
print(answer, "Colours have more than 5 letters in")