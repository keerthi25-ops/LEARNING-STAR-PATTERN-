import time
def hollowpyramid(n):
    print('-'*50)
    print('HOLLLOW PYRAMID')
    print('-'*50)
    print()
    for i in range(1, n + 1):
        if i == 1:
            print(" "*(n-i) + "*")
        elif i == n:
            print("*" * (2*n - 1))
        else:
            spaces_out = n - i
            spaces_in = 2*i - 3
            print(" " * spaces_out + "*" + " " * spaces_in + "*")
    print()
    time.sleep(1)
    inp = input("WANT ME TO TEACH U HOW TO CREATE A HOLLOW PYRAMID USING PYTHON?: yes/no: ").strip().lower()

    if inp == 'yes':
        time.sleep(1)
        print(f"{'-'*8}HERE YOU GO{'-'*8}")
        print("TAKE YOUR LAPTOP, OPEN SOURCES LIKE NOTEPAD++, VSCODE OR ANY ONLINE COMPILER")
        inp1 = input('IF yes, WE CAN CONTINUE: ').strip().lower()

        if inp1 == 'yes':
            print('WE HAVE TO PRINT A PYRAMID WITH ONLY BORDER STARS')
            print('INSIDE SHOULD BE EMPTY (HOLLOW)')
            time.sleep(1)

            print('ROW WISE UNDERSTANDING:')
            print('   ROW 1 → 4 SPACES + 1 STAR')
            print('   ROW 2 → 3 SPACES + 1 STAR + 1 SPACE + 1 STAR')
            print('   ROW 3 → 2 SPACES + 1 STAR + 3 SPACES + 1 STAR')
            print('   ROW 4 → 1 SPACE  + 1 STAR + 5 SPACES + 1 STAR')
            print('   ROW 5 → 9 STARS (FULL BASE)')
            time.sleep(2)

            print('NOW LET US BREAK THE LOGIC')
            print('OUTER SPACES = n - i')
            print('INNER SPACES = 2*i - 3')
            time.sleep(1)

            inp2 = input('LETS MOVE INTO THE CODE: TYPE yes: ').strip().lower()
            if inp2 == 'yes':
                print('IT GOES LIKE THIS:')
                print()
                print('     n = 5')
                print('     for i in range(1, n+1):')
                print('         if i == 1:')
                print("             print(' '*(n-i) + '*')")
                print('         elif i == n:')
                print("             print('*'*(2*n - 1))")
                print('         else:')
                print('             outer_spaces = n - i')
                print('             inner_spaces = 2*i - 3')
                print("             print(' '*outer_spaces + '*' + ' '*inner_spaces + '*')")
                print()
                print('WHY THIS WORKS?')
                print('- First row has only one star')
                print('- Last row is fully filled')
                print('- Middle rows have two boundary stars')
                time.sleep(1)

                print('IMPORTANT NOTE:')
                print('- Hollow pyramid always has empty middle')
                print('- Inner spaces increase by 2 every row')
                print()
                print('AMAZING')
                print('YOU LEARNED HOW TO CREATE A HOLLOW PYRAMID USING PYTHON')
