speed = int(input("Enter vehicle speed: "))

if speed <= 60:
    print("No Fine")
elif speed <= 80:
    print("Fine: Rs.500")
else:
    print("Fine: Rs.1000")