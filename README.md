# NLP Pipeline & Text Classification

Small Python scripts for learning Natural Language Processing (NLP). The main one, `text_classification.py`, turns Yelp reviews into training and test files for a star-rating classifier built with [fastText](https://fasttext.cc/).

| File | What it does |
| --- | --- |
| `text_classification.py` | Prepares Yelp review data in fastText format |
| `nlp_pipeline.py` | Finds named entities (people, places, dates) in a sample text with spaCy |
| `data_scrubber.py` | Replaces people's names in a sample text with `[REDACTED]` |

## Text classification

**Goal:** given the text of a review, predict its star rating.

The script currently covers **data preparation only**. It does not train a model.

### How it works

1. Reads the Yelp reviews file one line at a time (one JSON object per line).
2. Takes the `stars` and `text` fields.
3. Removes newlines, lowercases the text and puts spaces around `. ! ? , ' / ( )`, so that `good!` and `good` count as the same word.
4. Writes each review as a fastText line: a label followed by the text.
5. Randomly sends about 10% of reviews to the test file and the rest to the training file.

Example (illustrative):

```
Input:   {"stars": 5.0, "text": "Great food, friendly staff!"}
Output:  __label__5.0 great food ,  friendly staff ! 
```

### Setup

You need Python 3. Data preparation uses only the standard library.

1. Clone the repo:

   ```bash
   git clone https://github.com/Daniel-Olat/NLP-Pipeline-Text-Classification.git
   cd NLP-Pipeline-Text-Classification
   ```

2. Download the [Yelp Open Dataset](https://www.yelp.com/dataset) and place `yelp_academic_dataset_review.json` in the project folder. It is large and is not included in this repo.

3. Run the script from the project folder:

   ```bash
   python text_classification.py
   ```

### Output

| File | Contents |
| --- | --- |
| `fasttext_data_training.txt` | About 90% of reviews, for training |
| `fasttext_data_test.txt` | About 10% of reviews, for testing |

The split is random, so it changes on every run.

### Training a model (next step)

This is not part of the script yet. With fastText installed (`pip install fasttext`), you can train and evaluate a model like this:

```python
import fasttext

model = fasttext.train_supervised("fasttext_data_training.txt")
model.save_model("reviews_model.bin")

count, precision, recall = model.test("fasttext_data_test.txt")
print(f"Tested on {count} reviews, precision: {precision:.3f}")
```

## Other scripts

Both use spaCy and its large English model:

```bash
pip install spacy
python -m spacy download en_core_web_lg
python nlp_pipeline.py
python data_scrubber.py
```

`data_scrubber.py` only redacts names that spaCy detects as people. It does not remove emails, phone numbers or addresses, and it can miss names, so don't rely on it to anonymise sensitive data.
