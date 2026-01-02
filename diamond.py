import time
def diamond(n):
    print('-'*50)
    print('DIAMOND')
    print('-'*50)
    print()
    for i in range(1, n + 1):
        print(" "*(n-i) + "*"*(2*i - 1))
    for i in range(n-1, 0, -1):
        print(" "*(n-i) + "*"*(2*i - 1))
    print()
    time.sleep(1)
    inp = input("WANT ME TO TEACH U HOW TO CREATE A DIAMOND PATTERN USING PYTHON?: yes/no: ").strip().lower()

    if inp == 'yes':
        time.sleep(1)
        print(f"{'-'*8}HERE YOU GO{'-'*8}")
        print("TAKE YOUR LAPTOP, OPEN SOURCES LIKE NOTEPAD++, VSCODE OR ANY ONLINE COMPILER")
        inp1 = input('IF yes, WE CAN CONTINUE: ').strip().lower()

        if inp1 == 'yes':
            print('A DIAMOND IS MADE USING TWO PYRAMIDS')
            print('1) TOP → FULL PYRAMID')
            print('2) BOTTOM → INVERTED FULL PYRAMID')
            time.sleep(1)

            print('ROW WISE UNDERSTANDING (TOP PART):')
            print('   ROW 1 → 4 SPACES + 1 STAR')
            print('   ROW 2 → 3 SPACES + 3 STARS')
            print('   ROW 3 → 2 SPACES + 5 STARS')
            print('   ROW 4 → 1 SPACE  + 7 STARS')
            print('   ROW 5 → 0 SPACE  + 9 STARS')
            time.sleep(2)

            print('ROW WISE UNDERSTANDING (BOTTOM PART):')
            print('   ROW 6 → 1 SPACE  + 7 STARS')
            print('   ROW 7 → 2 SPACES + 5 STARS')
            print('   ROW 8 → 3 SPACES + 3 STARS')
            print('   ROW 9 → 4 SPACES + 1 STAR')
            time.sleep(2)

            print('NOW LET US BREAK THE LOGIC')
            print('FOR BOTH PARTS:')
            print('SPACES = n - i')
            print('STARS  = 2*i - 1')
            time.sleep(1)

            inp2 = input('LETS MOVE INTO THE CODE: TYPE yes: ').strip().lower()
            if inp2 == 'yes':
                print('IT GOES LIKE THIS:')
                print()
                print('     n = 5')
                print('     # TOP PYRAMID')
                print('     for i in range(1, n+1):')
                print('         print(" "*(n-i) + "*"*(2*i - 1))')
                print()
                print('     # BOTTOM PYRAMID')
                print('     for i in range(n-1, 0, -1):')
                print('         print(" "*(n-i) + "*"*(2*i - 1))')
                print()
                print('WHY THIS WORKS?')
                print('- Top loop builds the pyramid upward')
                print('- Bottom loop mirrors it downward')
                print('- Middle row is printed only once')
                time.sleep(1)

                print('IMPORTANT NOTE:')
                print('- Diamond height = (2*n - 1)')
                print('- Diamond is always symmetric')
                print()
                print('AMAZING')
                print('YOU LEARNED HOW TO CREATE A DIAMOND STAR PATTERN USING PYTHON')
