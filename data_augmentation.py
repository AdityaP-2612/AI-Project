
synonyms = {
    "announced": "declared",
    "released": "published",
    "claims": "states",
    "secret": "hidden",
    "cancelled": "called off",
    "free": "unlimited",
    "viral": "widely shared"
}

def augment_sentence(sentence):
    words = sentence.split()
    new_words = []

    for word in words:
        key = word.lower().strip(".,")
        if key in synonyms:
            new_words.append(synonyms[key])
        else:
            new_words.append(word)

    return " ".join(new_words)