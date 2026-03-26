from django.http import HttpResponse


def vc(request, sentence):
    vowels = "aeiouAEIOU"
    vowel_count = 0
    consonant_count = 0
    vowel_list = []
    consonant_list = []
    for letter in sentence:
        if letter.isalpha():  # check if it's a letter
            if letter in vowels:
                vowel_count += 1
                vowel_list.append(letter)
            else:
                consonant_count += 1
                consonant_list.append(letter)
    # Create simple HTML output
    result = f"<h1>Vowels: {vowel_count}, Consonants: {consonant_count}</h1>"
    result += f"<p>Vowels: {', '.join(vowel_list)}</p>"
    result += f"<p>Consonants: {', '.join(consonant_list)}</p>"
    return HttpResponse(result)
