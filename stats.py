def count_words(booktext):
    word_list = booktext.split()
    return len(word_list)

def get_char_count(booktext):
    chars = {}
    for letter in booktext:
        lletter = letter.lower()
        if lletter in chars:
            chars[lletter] += 1
        else:
            chars[lletter] = 1
    return chars

def sort_on(items):
    return items["count"]

def sort_char_dict(char_dict):
    char_list = list(char_dict)
    char_dict_list = []
    for letter in char_list:
        char_dict_list.append({"letter": letter, "count": char_dict[letter]})
    char_dict_list.sort(key=sort_on, reverse=True)
    return char_dict_list
