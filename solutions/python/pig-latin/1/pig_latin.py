VOWELS = 'aeiou'

def translate(text):
    result = []

    for word in text.split():

        # Rule 1: Begins with a vowel or "xr" or "yt"
        if word[0] in VOWELS or word.startswith(('xr', 'yt')):
            result.append(word + 'ay')
            continue

        i = 0

        while i < len(word):

            # Rule 3: Treat "qu" as consonant substring
            if word[i:i+2] == 'qu':
                i += 2
                break

            # Rule 2: Stop at the first vowel
            if word[i] in VOWELS:
                break

            # Rule 4: Treat 'y' as a vowel after consonants
            if word[i] == 'y' and i > 0:
                break

            i += 1

        result.append(word[i:] + word[:i] + 'ay')
    
    return ' '.join(result)