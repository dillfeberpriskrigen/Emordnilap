#!/usr/bin/python3
import requests, json

def getdefinition(word):
    WORD = word
    url = f'https://api.dictionaryapi.dev/api/v2/entries/en/{WORD}'
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        #print("name: ",data[0]["word"],"phonetic: ",data[0]['phonetic'], " \ndefinition: ", data[0]['meanings'][0]['definitions'][0]['definition'])
        definition = str("definition: " + data[0]['meanings'][0]['definitions'][0]['definition'])
        return definition
    else: return False
def make(emordinlap_pairs):
    data_with_definitions = []
    for pair in emordinlap_pairs:
        word1, word2 = pair
        definition1 = getdefinition(word1)
        definition2 = getdefinition(word2)
        if definition1 !=False and definition2 != False: 
            data_with_definitions.append({
                'word1': word1,
                'definition1': definition1,
                'word2': word2,
                'definition2': definition2
                })
    return data_with_definitions


file_path = 'data.json'

with open(file_path, 'r') as json_file:
    data_from_file = json.load(json_file)


print(data_from_file[23:50])
emordnilaps_defined = make(data_from_file)


file_path = 'emordnilaps_defined.json'

with open(file_path, 'w') as json_file:
    json.dump(emordnilaps_defined, json_file, indent=4)

