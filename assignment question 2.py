record=input("enter record")
parts=record.split(",")
if len(parts)!=3:
    print("error:invalid format")
else:
    name=" ".join(parts[0].split()).title()
    roll=parts[1].strip().upper()
if not name:
     print("error:name is empty")
elif not(roll.startswith("CS-") and len(roll)==11):
     print("error:invalid roll number")
else:
    mark= parts[2].split(";")
    if len(mark) !=3:
        print("error:enter 3 marks")
    else:
        mark1= mark[0].strip()
        mark2= mark[1].strip()
        mark3= mark[2].strip()
    if not(mark1.isdigit() and mark2.isdigit() and mark3.isdigit()):
         print("error:mark musb be in digit")
    else:
        a= int(mark1)
        b= int(mark2)
        c= int(mark3)
    if not(0<=a<=100 and 0<=b<=100 and 0<=c<=100):
         print("error:mark must be 0 to 100")
    else:
        total=a+b+c
        avg=total/3
        high=a
        if b>high:
            high=b
        if c>high:
            high=c
        words=name.lower().split()
        username=words[0][0]+words[-1]+roll[-3:]
        print("name",name)
        print("roll",roll)
        print("total",total)
        print(f"average:{avg:.2f}")
        print("highest",high)
        print("username",username)
    
