#!/usr/bin/python3

import json 
words = []
with open('words.txt','r', encoding='utf-8') as f:
    for line in f:
        words.append(line.strip())

emordnilaps = []
word_set = set(words)
filtered_words = [word for word in words if not word.isupper()]

for word in filtered_words:
    reversed_word = word[::-1] #Vänder på ordet
    if reversed_word in word_set and reversed_word != word: # Om det är ett emordnilap men inte palindrom.. Vill jag exkludera palindrom?
        emordnilaps.append((word, reversed_word))

# Jag borde kolla alla konjugeringar 

data_as_lists = [list(item) for item in emordnilaps]

file_path = 'data.json'

with open(file_path, 'w') as json_file:
    json.dump(data_as_lists, json_file, indent=4)

