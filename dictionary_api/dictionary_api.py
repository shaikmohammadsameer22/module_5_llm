"""
Contains logic for retrieving word definitions from a public dictionary API and formatting results.
"""

import requests

def get_definition_by_word(word):
    base_url = f'https://api.dictionaryapi.dev/api/v2/entries/en/{word}'
    response = requests.get(base_url)
    response.raise_for_status()
    return response.json()

def format_dictionary_data(def_json):
    if not def_json or not isinstance(def_json, list):
        return "No definition found."
    entry = def_json[0]
    word = entry.get('word', '')
    meanings = entry.get('meanings', [])
    formatted = [f"Word: {word}"]
    for meaning in meanings:
        part_of_speech = meaning.get('partOfSpeech', '')
        definitions = meaning.get('definitions', [])
        for d in definitions:
            definition = d.get('definition', '')
            example = d.get('example', '')
            synonyms = ', '.join(d.get('synonyms', []))
            antonyms = ', '.join(d.get('antonyms', []))
            formatted.append(f"Part of Speech: {part_of_speech}\nDefinition: {definition}\nExample: {example}\nSynonyms: {synonyms}\nAntonyms: {antonyms}")
    return '\n\n'.join(formatted)
