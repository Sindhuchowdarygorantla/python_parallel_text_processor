import os
import re
import glob
from multiprocessing import Pool

# Word lists
positive_words = ["good", "excellent", "happy", "love", "great", "amazing"]
negative_words = ["bad", "poor", "sad", "hate", "terrible", "worst"]


def create_sample_files():
    """Create a folder `text_files` and at least 5 sample .txt files.
    Each file contains multiple comment lines (one comment per line).
    """
    dir_path = os.path.join(os.getcwd(), "text_files")
    os.makedirs(dir_path, exist_ok=True)

    samples = {
        "comments1.txt": [
            "I love this product, it is absolutely amazing.",
            "This is the worst experience, really terrible.",
            "Good value for money and excellent support.",
            "I am so happy with the service.",
        ],
        "comments2.txt": [
            "Poor packaging but the item is great.",
            "I hate the slow delivery, very bad timing.",
            "Amazing design and good battery life.",
        ],
        "comments3.txt": [
            "The support was poor and the product broke soon.",
            "Excellent features, love the UI.",
            "Worst update ever, makes me sad.",
        ],
        "comments4.txt": [
            "Good job on the improvements.",
            "I am unhappy and hate the new layout.",
            "Great work! Keep it up.",
        ],
        "comments5.txt": [
            "The overall experience was amazing and I love it.",
            "Bad customer service ruined the day.",
            "Not excellent, but not the worst either.",
        ],
    }

    for fname, lines in samples.items():
        path = os.path.join(dir_path, fname)
        with open(path, "w", encoding="utf-8") as f:
            for line in lines:
                f.write(line + "\n")
    
    print(f"Created {len(samples)} sample files in 'text_files' folder.")


def calculate_sentiment_score(text: str) -> int:
    """Calculate sentiment score for a given text.

    - Split text into words (simple word tokenization)
    - +1 for each positive word
    - -1 for each negative word
    """
    if not text:
        return 0
    words = re.findall(r"\b\w+\b", text.lower())
    score = 0
    for w in words:
        if w in positive_words:
            score += 1
        if w in negative_words:
            score -= 1
    return score


def process_file(file_path: str):
    """Process one file: calculate sentiment for each line.

    Returns a tuple: (file_name, processed_count, positive_count, negative_count, details)
    details is a list of (comment, score) tuples for display.
    """
    processed = 0
    positive = 0
    negative = 0
    details = []

    file_name = os.path.basename(file_path)
    
    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            comment = line.strip()
            if not comment:
                continue
            score = calculate_sentiment_score(comment)
            details.append((comment, score))
            processed += 1
            if score > 0:
                positive += 1
            elif score < 0:
                negative += 1

    return file_name, processed, positive, negative, details


def main():
    # Create sample files if text_files folder is missing or empty
    tfolder = os.path.join(os.getcwd(), "text_files")
    if not (os.path.isdir(tfolder) and os.listdir(tfolder)):
        create_sample_files()

    # Find text files
    files = glob.glob(os.path.join(tfolder, "*.txt"))
    if not files:
        print("No text files found in 'text_files' folder. Exiting.")
        return

    print(f"\nProcessing {len(files)} file(s) in parallel...\n")

    # Use multiprocessing Pool to process files in parallel
    with Pool() as pool:
        results = pool.map(process_file, files)

    # Aggregate results and display
    total_processed = 0
    total_positive = 0
    total_negative = 0

    print("=" * 80)
    print("SENTIMENT ANALYSIS RESULTS")
    print("=" * 80)

    for file_name, processed, positive, negative, details in results:
        total_processed += processed
        total_positive += positive
        total_negative += negative

        print(f"\nFile: {file_name}")
        print(f"  Comments processed: {processed}")
        print(f"  Positive: {positive}, Negative: {negative}, Neutral: {processed - positive - negative}")
        print(f"  Details:")
        for comment, score in details:
            sentiment_label = "+" if score > 0 else ("-" if score < 0 else "0")
            print(f"    [{sentiment_label}{abs(score):2d}] {comment[:70]}")

    print("\n" + "=" * 80)
    print("SUMMARY")
    print("=" * 80)
    print(f"Total comments processed: {total_processed}")
    print(f"Positive comments (score > 0): {total_positive}")
    print(f"Negative comments (score < 0): {total_negative}")
    print(f"Neutral comments (score = 0): {total_processed - total_positive - total_negative}")
    print("=" * 80)


if __name__ == "__main__":
    main()
