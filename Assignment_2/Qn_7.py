def key_value(sentence):
    # Initialize empty dictionary
    char_count = {}
    
    # Loop through each character in the sentence
    for char in sentence:
        if char != " ":  # Exclude spaces
            if char in char_count:
                char_count[char] += 1
            else:
                char_count[char] = 1
    
    return char_count

# Example usage
text = input("Enter a sentence: ")
result = key_value(text)
print("\nCharacter frequency (excluding spaces):")
print(result)