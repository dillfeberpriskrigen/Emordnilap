#!/bin/usr/python3 

import json 

file_path= "emordnilaps_defined.json"
with open(file_path, 'r') as json_file:
    data_from_file = json.load(json_file)



print("Word: " + data_from_file[0]["word1"] +" - "+ data_from_file[0]["definition1"]  + "\n "+"Word: "+ data_from_file[0]["word2"]+" - " + data_from_file[0]["definition2"]  )


output_file = "wordlist.md"

def create_markdown_table(data, file_name):
    with open(file_name, "w") as f:
        f.write("| Word  1     | Definition  1 | Word 2 | Definition 2                          |\n")
        f.write("|------------|----------------|---------|--------------|\n")
        
        for i in range(len(data)):
            f.write("| " + data_from_file[i]["word1"] +" | "+ data_from_file[i]["definition1"]  + " | "+ data_from_file[i]["word2"]+" | " + data_from_file[i]["definition2"] +" |\n" )
            f.write("|------------|----------------|---------|--------------|\n")



# Generate the markdown file
create_markdown_table(data_from_file, output_file)

print(f"Markdown file '{output_file}' created successfully.")