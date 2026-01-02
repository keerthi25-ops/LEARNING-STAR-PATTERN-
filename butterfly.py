import time
def butterfly(n):
    print('-'*50)
    print('BUTTERFLY')
    print('-'*50)
    print()
    for i in range(1, n + 1):
        print("*" * i + " " * (2*(n-i)) + "*" * i)
    for i in range(n, 0, -1):
        print("*" * i + " " * (2*(n-i)) + "*" * i)
    print()
    time.sleep(1)
    inp = input("WANT ME TO TEACH U HOW TO CREATE A BUTTERFLY PATTERN USING PYTHON?: yes/no: ").strip().lower()

    if inp == 'yes':
        time.sleep(1)
        print(f"{'-'*8}HERE YOU GO{'-'*8}")
        print("TAKE YOUR LAPTOP, OPEN SOURCES LIKE NOTEPAD++, VSCODE OR ANY ONLINE COMPILER")
        inp1 = input('IF yes, WE CAN CONTINUE: ').strip().lower()

        if inp1 == 'yes':
            print('A BUTTERFLY HAS TWO PARTS')
            print('1) UPPER WINGS')
            print('2) LOWER WINGS (MIRROR IMAGE)')
            time.sleep(1)

            print('ROW WISE UNDERSTANDING (UPPER PART):')
            print('   ROW 1 → 1 STAR + 8 SPACES + 1 STAR')
            print('   ROW 2 → 2 STARS + 6 SPACES + 2 STARS')
            print('   ROW 3 → 3 STARS + 4 SPACES + 3 STARS')
            print('   ROW 4 → 4 STARS + 2 SPACES + 4 STARS')
            print('   ROW 5 → 5 STARS + 0 SPACE  + 5 STARS')
            time.sleep(2)

            print('ROW WISE UNDERSTANDING (LOWER PART):')
            print('   ROW 6 → 4 STARS + 2 SPACES + 4 STARS')
            print('   ROW 7 → 3 STARS + 4 SPACES + 3 STARS')
            print('   ROW 8 → 2 STARS + 6 SPACES + 2 STARS')
            print('   ROW 9 → 1 STAR  + 8 SPACES + 1 STAR')
            time.sleep(2)

            print('NOW LET US BREAK THE LOGIC')
            print('LEFT STARS   = i')
            print('RIGHT STARS  = i')
            print('MIDDLE SPACE = 2 * (n - i)')
            time.sleep(1)

            inp2 = input('LETS MOVE INTO THE CODE: TYPE yes: ').strip().lower()
            if inp2 == 'yes':
                print('IT GOES LIKE THIS:')
                print()
                print('     n = 5')
                print('     # UPPER PART')
                print('     for i in range(1, n+1):')
                print("         print('*'*i + ' '*(2*(n-i)) + '*'*i)")
                print()
                print('     # LOWER PART')
                print('     for i in range(n, 0, -1):')
                print("         print('*'*i + ' '*(2*(n-i)) + '*'*i)")
                print()
                print('WHY THIS WORKS?')
                print('- Stars increase then decrease symmetrically')
                print('- Middle space shrinks then expands')
                print('- Pattern looks like butterfly wings')
                time.sleep(1)

                print('IMPORTANT NOTE:')
                print('- Butterfly height = 2*n')
                print('- Middle row is printed twice (upper & lower)')
                print()
                print('AMAZING 🦋')
                print('YOU LEARNED HOW TO CREATE A BUTTERFLY STAR PATTERN USING PYTHON')
