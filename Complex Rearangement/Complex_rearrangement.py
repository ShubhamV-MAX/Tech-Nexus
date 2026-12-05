def complex_Shift(word):
    """ 
    This a a function defined to perforn 
    Shifting operations on the password.
    
    Argument:
        word(str): A single word from the user

    Return:
        line(str): A single word on which Rearangement Operation has been performed upon 
    
    """
    
    if not word:
        return ""
    
    parts = list(word)
    n = len(parts)
    mid = n // 2
    joint = [parts[mid]]  # Start with the middle character
    for i in range(1, n // 2 + 1):
        right = mid + i
        left = mid - i
        if left >= 0 :
            joint.append(parts[left])
        if right < n:
            joint.append(parts[right])
    
    print(joint)
    a_word = "".join(joint)

    return a_word

def main():
    """
    Main function for Execution of the code.

    """
    try:
        word = input(f"Give me a word:").strip()
    except (KeyboardInterrupt, EOFError):
        print("\nInput interrupted. Exiting the program.")
        return
    
    if word is not word.isalpha():
        print("Enter a Valid word.")
    else:
        a_word = complex_Shift(word)
        print(f"The Cipher word is: {a_word}")

    return None

if __name__ == "__main__" :
    main()
