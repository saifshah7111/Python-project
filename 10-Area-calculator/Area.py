print('''
Type 1 to find area of square
Type 2 to find area of circle
Type 3 to find area of triangle
Type 4 to find area of rectangle'''
)
print('')
def area():
    Area = int(input('Enter number: '))
    if Area == 1:
        sidesquare = float(input('side of square(cm): '))
        print(f'Area of square = {sidesquare*sidesquare} cm²')
    elif Area == 2:
        radius = float(input('radius of circle(cm): '))  
        print(f'Area of circle = {3.14*(radius*radius)} cm²')
    elif Area == 3:
        tri_length = float(input('length of triangle(cm): '))  
        tri_base = float(input('breadth of triangle(cm): ')) 
        print(f'Area of triangle = {0.5*tri_length*tri_base} cm²') 
    elif Area == 4:
        rec_length = float(input('length of rectangle(cm): '))    
        rec_breadth = float(input('breadth of rectangle(cm): '))   
        print(f'Area of rectangle = {rec_length*rec_breadth} cm²') 
    else:
        print("Enter the followings")      
area()
yn = ""     
while yn != "No" and yn != "N":
    print("-----------------------------")
    yn = str(input("Want to continue? : ")).title()
    print("-----------------------------")
    if yn == "Yes" or yn == "Y":
        area()
    elif yn == "No" or yn == "N":   
        print("Exit-") 
    else:
        print("Please enter Yes or No")          
