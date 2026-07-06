from .pdf_extractor import extract_text
from .text_cleaner import clean_text
from .sentence_segmenter import get_sentences
from .sentence_filter import is_valid_sentence

from .concept_extractor import extract_definition

from .relation_extractor import extract_relations
from .fact_pipeline import generate_fact_pipeline
from .mcq_builder_v2 import build_mcq_v2
from .reverse_mcq_generator import build_reverse_mcq


def generate_mcqs(pdf_path):

    # ---------------------------------
    # Extract Text
    # ---------------------------------

    text = extract_text(pdf_path)

    cleaned_text = clean_text(text)

    sentences = get_sentences(cleaned_text)

    sentences = [

        s for s in sentences

        if is_valid_sentence(s)

    ]

    # ---------------------------------
    # Extract Definitions
    # ---------------------------------

    all_definitions = []

    for sentence in sentences:

        definition = extract_definition(
            sentence
        )

        if definition:

            all_definitions.append(
                definition
            )

    # ---------------------------------
    # Concept MCQs
    # ---------------------------------

    concept_mcqs = []

    if len(all_definitions) >= 4:

        for definition in all_definitions:

            mcq = build_mcq_v2(
                definition,
                all_definitions
            )

            concept_mcqs.append(
                mcq
            )

    # ---------------------------------
    # Reverse MCQs
    # ---------------------------------

    reverse_mcqs = []

    if len(all_definitions) >= 4:

        for definition in all_definitions:

            mcq = build_reverse_mcq(
                definition,
                all_definitions
            )

            reverse_mcqs.append(
                mcq
            )

    # ---------------------------------
    # Fact MCQs
    # ---------------------------------

    fact_mcqs = generate_fact_pipeline(
        sentences
    )

    # ---------------------------------
    # Return Everything
    # ---------------------------------

    return {

        "concept_mcqs":
            concept_mcqs,

        "reverse_mcqs":
            reverse_mcqs,

        "fact_mcqs":
            fact_mcqs

    }