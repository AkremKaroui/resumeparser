import spacy
import jsonlines
from spacy.cli import download

download('en_core_web_sm')
nlp = spacy.load('en_core_web_sm')

# Create list with entity labels from jsonl file
with jsonlines.open("skill_patterns.jsonl") as f:
    created_entities = [line['label'].upper() for line in f.iter()]


def add_newruler_to_pipeline(skill_pattern_path):
    '''Reads in all created patterns from a JSONL file and adds it to the pipeline after PARSER and before NER'''

    #     new_ruler = EntityRuler(nlp).from_disk(skill_pattern_path)
    ruler = nlp.add_pipe("entity_ruler", after='parser')
    ruler.from_disk(skill_pattern_path)  # loads patterns only


def create_skill_set(doc):
    '''Create a set of the extracted skill entities of a doc'''

    return set([ent.label_.upper()[6:] for ent in doc.ents if 'skill' in ent.label_.lower()])


add_newruler_to_pipeline("skill_patterns.jsonl")


def parse_skills(text):
    return list(create_skill_set(nlp(text)))
