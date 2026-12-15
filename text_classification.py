import json
from pathlib import Path

project_dir = Path(__file__).resolve().parent
reviews_filename = "yelp_academic_dataset_review.json"
reviews_data = project_dir / "dataset" / reviews_filename
if not reviews_data.exists():
    reviews_data = project_dir / reviews_filename
fasttext_data = project_dir / "fasttext_data.txt"

with reviews_data.open(encoding="utf-8") as input_file, fasttext_data.open("w", encoding="utf-8") as output:
    for data_point in input_file:
        review_data = json.loads(data_point)
        rating = review_data['stars']
        review_text = review_data['text'].replace("\n", " ")
        fasttext_data_point = "__label__{} {}".format(rating, review_text)
        output.write(fasttext_data_point + "\n")