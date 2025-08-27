def count_words(text):
    return len(text.split())

def count_characters(text):
    counts = {}
    for ch in text.lower():
        counts[ch] = counts.get(ch, 0) + 1
    return counts

def get_char_count_analysis(char_counts):
    def get_count(item):
        return item["num"]
    
    char_list = []
    for char, count in char_counts.items():
        if char.isalpha():
            char_list.append({"char": char, "num": count})
    
    char_list.sort(key=get_count, reverse=True)
    return char_list
