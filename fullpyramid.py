import time
def fullpyramid(n):
    print('-'*50)
    print('FULL PYRAMID')
    print('-'*50)
    print()
    for i in range(1,n+1):
        print(' '*(n-i)+'*'*((2*i)-1),end='')
    print()
    time.sleep(1)
    inp = input("WANT ME TO TEACH U HOW TO CREATE A FULL PYRAMID USING PYTHON?: yes/no: ").strip().lower()

    if inp == 'yes':
        time.sleep(1)
        print(f"{'-'*8}HERE YOU GO{'-'*8}")
        print("TAKE YOUR LAPTOP, OPEN SOURCES LIKE NOTEPAD++, VSCODE OR ANY ONLINE COMPILER")
        inp1 = input('IF yes, WE CAN CONTINUE: ').strip().lower()

        if inp1 == 'yes':
            print('WE HAVE TO PRINT A CENTERED PYRAMID')
            print('SO BOTH SPACES AND STARS ARE IMPORTANT')
            time.sleep(1)

            print('ROW WISE UNDERSTANDING:')
            print('   ROW 1 → 4 SPACES + 1 STAR')
            print('   ROW 2 → 3 SPACES + 3 STARS')
            print('   ROW 3 → 2 SPACES + 5 STARS')
            print('   ROW 4 → 1 SPACE  + 7 STARS')
            print('   ROW 5 → 0 SPACE  + 9 STARS')
            time.sleep(2)

            print('NOW LET US BREAK THE LOGIC')
            print('SPACES = n - i')
            print('STARS  = 2*i - 1')
            time.sleep(1)

            inp2 = input('LETS MOVE INTO THE CODE: TYPE yes: ').strip().lower()
            if inp2 == 'yes':
                print('IT GOES LIKE THIS:')
                print()
                print('     n = 5')
                print('     for i in range(1, n+1):')
                print('         spaces = n - i')
                print('         stars = 2*i - 1')
                print("         print(' ' * spaces + '*' * stars)")
                print()
                print('WHY THIS WORKS?')
                print('- Spaces push stars to the center')
                print('- Stars increase by 2 every row')
                print('- Pattern stays symmetric')
                time.sleep(1)

                print('IMPORTANT NOTE:')
                print('- Full pyramid always has odd number of stars')
                print('- Center alignment is achieved using spaces')
                print()
                print('AMAZING')
                print('YOU LEARNED HOW TO CREATE A FULL PYRAMID USING PYTHON')
