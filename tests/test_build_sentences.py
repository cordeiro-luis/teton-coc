import pytest
import json
from unittest.mock import call
from build_sentences import (
    get_seven_letter_word,
    parse_json_from_file,
    choose_sentence_structure,
    get_pronoun, get_article,
    get_word,
    fix_agreement,
    build_sentence,
    structures,
    pronouns,
    articles)

def test_get_seven_letter_word(mocker):
    
    prompt = "Please enter a word with at least 7 letters: "

    # Valid path: 7+ letter word returns uppercase
    mock_input = mocker.patch("builtins.input", return_value="Cordeiro")
    assert get_seven_letter_word() == "CORDEIRO"

    # Error path: fewer than 7 letters raises ValueError
    mock_input.return_value = "Luis"
    with pytest.raises(ValueError):
        get_seven_letter_word()

    # Check both calls to input were made with the correct prompt
    mock_input.assert_has_calls([call(prompt), call(prompt)], any_order=True)

def test_parse_json_from_file(tmp_path):

    # Create a temporary file with a valid dummy json content for testing
    test_data = {"myKey": "dummy value"}
    file_path = tmp_path / "test.json"
    with open(file_path, "w") as f:
        json.dump(test_data, f)

    # Call the function under test
    result = parse_json_from_file(file_path)

    # Assert the result
    assert result == test_data 

    # Create a temporary file with an invalid dummy json content for testing
    invalid_data = "myKey=dummy value}"
    file_path = tmp_path / "invalid.json"
    with open(file_path, "w") as f:
        f.write(invalid_data)

    # Call the function under test and assert it raises a JSONDecodeError
    with pytest.raises(json.JSONDecodeError):
        parse_json_from_file(file_path)

    #
    # Open a temporary file that was never created
    # i.e. no write was done to it, so it doesn't exist
    #
    non_existing_file = tmp_path / "non_existing.json"
    # Call the function under test and assert it raises a FileNotFoundError
    with pytest.raises(FileNotFoundError):
        parse_json_from_file(non_existing_file)

def test_choose_sentence_structure():
    
    # Call the function under test
    result = choose_sentence_structure()

    # Assert the result is one of the known structures
    assert result in structures

def test_get_pronoun():
    # Call the function under test
    result = get_pronoun()

    # Assert the result is one of the known pronouns
    assert result in pronouns

def test_get_article():
    # Call the function under test
    result = get_article()

    # Assert the result is one of the known articles
    assert result in articles

def test_get_word():
    # Create a dummy speech part list for testing
    speech_part = ["apple", "banana", "cherry", "date"]

    # Test with letter 'A' (index 0)
    assert get_word('A', speech_part) == "apple"

    # Test with letter 'D' (index 3)
    assert get_word('D', speech_part) == "date"

def test_fix_agreement():
    # Rule 1: "he" adds "s" at index + 2
    sentence_he = ["he", "fast", "run", "home"]
    fix_agreement(sentence_he)
    assert sentence_he == ["he", "fast", "runs", "home"]

    # Rule 2 true branch: "a" -> "an" when word at index + 2 starts with a vowel
    sentence_vowel = ["we", "want", "a", "new", "orange"]
    fix_agreement(sentence_vowel)
    assert sentence_vowel == ["we", "want", "an", "new", "orange"]

    # Rule 2 false branch: "a" stays "a" when word at index + 2 starts with a consonant
    sentence_consonant = ["we", "want", "a", "new", "lemon"]
    fix_agreement(sentence_consonant)
    assert sentence_consonant == ["we", "want", "a", "new", "lemon"]

    # Rule 3: "the" at index 0 adds "s" at index + 4
    sentence_the = ["the", "red", "bird", "can", "sing"]
    fix_agreement(sentence_the)
    assert sentence_the == ["the", "red", "bird", "can", "sings"]

def test_build_sentence(mocker):
    data = {
        "adjectives": ["fast", "small"],
        "nouns": ["cat", "mat"],
        "verbs": ["jump"],
        "adverbs": ["quickly"],
        "prepositions": ["over"],
    }

    mocker.patch("build_sentences.get_article", side_effect=["the", "a", "a", "the"])
    mocker.patch("build_sentences.get_pronoun", return_value="they")
    mocker.patch(
        "build_sentences.get_word",
        side_effect=[
            "fast", "cat", "quickly", "jump", "over", "small", "mat",
            "quickly", "jump", "fast", "cat", "over", "small", "mat",
        ],
    )

    result_art = build_sentence("ABCDEFG", structures[0], data)
    assert isinstance(result_art, str)
    assert result_art.startswith("The ")

    result_pro = build_sentence("ABCDEFG", structures[1], data)
    assert isinstance(result_pro, str)
    assert result_pro.startswith("They ")