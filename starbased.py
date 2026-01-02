import squarepattern as sp
import righttrileft as rtl
import righttrileft as rtr
import rightinvert as ri
import fullpyramid as fp
import hollowpyramid as hp
import diamond as d
import butterfly as b
def main():
    while True:
        print()
        print('WELCOME TO STAR PATTERN GAME')
        print("="*60)
        print('1-SQUARE STAR PATTERN')
        print('2-RIGHT ANGLE TRIANGLE(LEFT)')
        print('3-RIGHT ANGLE TRIANGLE(RIGHT)')
        print('4-RIGHT ANGLE TRIANGLE INVERTED')
        print('5-FULL PYRAMID')
        print('6-HOLLOW PYRAMID')
        print('7-DIAMOND')
        print('8-BUTTERFLY')
        print('='*60)
        opt=int(input('GIVE ME AN OPTION AND I GIVE YOU THE PATTERN:'))
        if opt==1:
            try:
                num=int(input('Enter a number:'))
                sp.square(num)
            except Exception as e:
                print("'-'EXCEPTIONAL ERROR:",e)    
        elif opt==2:
            try:
                num=int(input('enter a number:'))
                rtl.leftalinetri(num)
            except Exception as e:
                print("'-'EXCEPTIONAL ERROR:",e)
        elif opt==3:
            try:
                num=int(input('enter a number:'))
                rtr.rightalinetri(num)
            except Exception as e:
                print("'-'EXCEPTIONAL ERROR:,")
        elif opt==4:
            try:
                num=int(input('enter a number:'))
                ri.rightinverted(num)
            except Exception as e:
                print("'-'EXCEPTIONAL ERROR:",e)
        elif opt==5:
            try:
                num=int(input('enter a number:'))
                fp.fullpyramid(num)
            except Exception as e:
                print("'-'EXCEPTIONAL ERROR:",e)
        elif opt==6:
            try:
                num=int(input('enter a number:'))
                hp.hollowpyramid(num)
            except Exception as e:
                print("'-'EXCEPTIONAL ERROR:",e)
        elif opt==7:
            try:
                num=int(input('enter a number:'))
                d.diamond(num)
            except Exception as e:
                print("'-'EXCEPTIONAL ERROR:",e)
        elif opt==8:
            try:
                num=int(input('enter a number:'))
                b.butterfly(num)
            except Exception as e:
                print("'-'EXCEPTIONAL ERROR:",e)    
        else:
            print("'-'INVALID OPTION NUMBER:ENTER A NUMBER CORRECTLY")
        print()    
if __name__ == "__main__":
    main()                           
        

        