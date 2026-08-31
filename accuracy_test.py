"""
Transcription Accuracy Evaluation Suite
----------------------------------------
Measures the transcription accuracy of Whisper against known ground-truth reference transcripts.
Calculates Word Error Rate (WER) and Word Accuracy percentage across multiple test recordings.
"""

import os
import re
import string
from transcribe import transcribe_file


def normalize_text(text: str) -> list[str]:
    """
    Normalizes a text string into a list of lowercase words without punctuation.
    Ensures harmless punctuation and capitalization differences are not penalized as speech errors.
    """
    if not text:
        return []
    # Strip any Byte Order Mark (BOM) and clean text
    clean_text = text.replace("\ufeff", "").strip()
    # Remove punctuation
    translator = str.maketrans("", "", string.punctuation)
    clean_text = clean_text.translate(translator).lower()
    # Split by whitespace into individual words
    words = re.split(r"\s+", clean_text.strip())
    return [w for w in words if w]


def compute_word_errors(reference_words: list[str], hypothesis_words: list[str]) -> tuple[int, int, int, int]:
    """
    Computes word-level substitutions (S), deletions (D), and insertions (I)
    using the standard dynamic programming Levenshtein alignment.

    Returns:
        (substitutions, deletions, insertions, total_errors)
    """
    r_len = len(reference_words)
    h_len = len(hypothesis_words)

    # Initialize DP matrix: dp[i][j] = (errors, subs, dels, ins)
    dp = [[(0, 0, 0, 0) for _ in range(h_len + 1)] for _ in range(r_len + 1)]

    # Base cases: deletions when hypothesis is empty
    for i in range(1, r_len + 1):
        dp[i][0] = (i, 0, i, 0)

    # Base cases: insertions when reference is empty
    for j in range(1, h_len + 1):
        dp[0][j] = (j, 0, 0, j)

    for i in range(1, r_len + 1):
        for j in range(1, h_len + 1):
            if reference_words[i - 1] == hypothesis_words[j - 1]:
                # Exact match - no error added
                dp[i][j] = dp[i - 1][j - 1]
            else:
                # Option 1: Substitution
                prev_sub = dp[i - 1][j - 1]
                cost_sub = (prev_sub[0] + 1, prev_sub[1] + 1, prev_sub[2], prev_sub[3])

                # Option 2: Deletion (word in reference missing from hypothesis)
                prev_del = dp[i - 1][j]
                cost_del = (prev_del[0] + 1, prev_del[1], prev_del[2] + 1, prev_del[3])

                # Option 3: Insertion (extra word in hypothesis)
                prev_ins = dp[i][j - 1]
                cost_ins = (prev_ins[0] + 1, prev_ins[1], prev_ins[2], prev_ins[3] + 1)

                # Choose the path with minimal total errors
                best = min(cost_sub, cost_del, cost_ins, key=lambda x: x[0])
                dp[i][j] = best

    total_errors, subs, dels, ins = dp[r_len][h_len]
    return subs, dels, ins, total_errors


def evaluate_recording(audio_path: str, reference_path: str) -> dict:
    """
    Runs transcription on an audio file, reads its reference transcript,
    and calculates detailed accuracy metrics.
    """
    # Read reference transcript with utf-8-sig to automatically handle any BOM
    with open(reference_path, "r", encoding="utf-8-sig") as f:
        reference_text = f.read().strip()

    # Run transcription through the actual project pipeline
    generated_text = transcribe_file(audio_path, model_name="base", save_output=True) or ""

    ref_words = normalize_text(reference_text)
    hyp_words = normalize_text(generated_text)

    subs, dels, ins, total_errors = compute_word_errors(ref_words, hyp_words)
    ref_word_count = len(ref_words)

    if ref_word_count > 0:
        wer = total_errors / ref_word_count
        accuracy = max(0.0, (1.0 - wer) * 100.0)
    else:
        wer = 0.0
        accuracy = 100.0 if len(hyp_words) == 0 else 0.0

    return {
        "audio_file": os.path.basename(audio_path),
        "reference_text": reference_text,
        "generated_text": generated_text,
        "ref_word_count": ref_word_count,
        "hyp_word_count": len(hyp_words),
        "substitutions": subs,
        "deletions": dels,
        "insertions": ins,
        "total_errors": total_errors,
        "wer": wer,
        "accuracy": accuracy,
        "passed": accuracy >= 90.0,
    }


def run_accuracy_evaluation():
    print("=" * 80)
    print("STARTING FORMAL TRANSCRIPTION ACCURACY TESTING")
    print("=" * 80)

    test_cases = [
        ("test_dataset/test_01.wav", "test_dataset/test_01_reference.txt"),
        ("test_dataset/test_02.wav", "test_dataset/test_02_reference.txt"),
        ("test_dataset/test_03.wav", "test_dataset/test_03_reference.txt"),
        ("test_dataset/test_04.wav", "test_dataset/test_04_reference.txt"),
        ("test_dataset/test_05.wav", "test_dataset/test_05_reference.txt"),
    ]

    results = []
    total_ref_words = 0
    total_errors_all = 0
    total_subs = 0
    total_dels = 0
    total_ins = 0

    for audio_file, ref_file in test_cases:
        res = evaluate_recording(audio_file, ref_file)
        results.append(res)

        total_ref_words += res["ref_word_count"]
        total_errors_all += res["total_errors"]
        total_subs += res["substitutions"]
        total_dels += res["deletions"]
        total_ins += res["insertions"]

    # Print Detailed Table
    print("\n" + "=" * 80)
    print("FORMAL ACCURACY EVALUATION RESULTS TABLE")
    print("=" * 80)
    header = f"{'Recording':<14} | {'Ref Words':<10} | {'Subs':<6} | {'Dels':<6} | {'Ins':<6} | {'Errors':<7} | {'Accuracy':<10} | {'Status':<6}"
    print(header)
    print("-" * 80)

    for r in results:
        status_str = "PASS" if r["passed"] else "FAIL"
        row = (
            f"{r['audio_file']:<14} | "
            f"{r['ref_word_count']:<10} | "
            f"{r['substitutions']:<6} | "
            f"{r['deletions']:<6} | "
            f"{r['insertions']:<6} | "
            f"{r['total_errors']:<7} | "
            f"{r['accuracy']:>7.2f}%   | "
            f"{status_str:<6}"
        )
        print(row)

    print("-" * 80)

    # Overall Metrics Calculation
    overall_wer = (total_errors_all / total_ref_words) if total_ref_words > 0 else 0.0
    overall_accuracy = max(0.0, (1.0 - overall_wer) * 100.0)
    overall_passed = overall_accuracy >= 90.0

    summary_row = (
        f"{'TOTAL / OVERALL':<14} | "
        f"{total_ref_words:<10} | "
        f"{total_subs:<6} | "
        f"{total_dels:<6} | "
        f"{total_ins:<6} | "
        f"{total_errors_all:<7} | "
        f"{overall_accuracy:>7.2f}%   | "
        f"{'PASS' if overall_passed else 'FAIL':<6}"
    )
    print(summary_row)
    print("=" * 80)

    print("\n--- DETAILED TRANSCRIPT COMPARISONS ---")
    for i, r in enumerate(results, 1):
        clean_ref = r["reference_text"].replace("\ufeff", "").strip()
        print(f"\n[Test Case {i}: {r['audio_file']}]")
        print(f"  Reference : {clean_ref}")
        print(f"  Generated : {r['generated_text']}")
        print(f"  Accuracy  : {r['accuracy']:.2f}% (Errors: {r['total_errors']})")

    print("\n" + "=" * 80)
    print(f"OVERALL ACCURACY: {overall_accuracy:.2f}% (Requirement: >= 90.00%)")
    print(f"FINAL MILESTONE VERDICT: {'PASSED (>=90%)' if overall_passed else 'FAILED'}")
    print("=" * 80)

    return results, overall_accuracy, overall_passed


if __name__ == "__main__":
    run_accuracy_evaluation()
