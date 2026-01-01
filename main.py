#repo 1
question = input('Did you ever get in trouble? (y/n)')
def trouble(answer):
        if answer.lower() == 'y':
            print('okay')
            return True
        elif answer.lower() == 'n':
            print('Alrighty then')
            return False
        else:
            print('Next Question')

def cats():
    u = input('Do you like cats? (y/n)')
    if u.lower() == "y":
        print('Me too!')
        return False
    elif u.lower() == "n":
        print('Aww, why not?')
        return True
    else:
        print('Next Question')
        return None
    result = trouble(answer=question)
if __name__ == "__main__":
    trouble(answer=question)
cats()
