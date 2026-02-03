from nltk.translate.bleu_score import sentence_bleu
from rouge_score import rouge_scorer

class MetricsAgent:
    @staticmethod
    def evaluate_bleu_rouge(answer, ground_truth):
        if not ground_truth:
            return {}
        reference = [ground_truth.split()]
        candidate = answer.split()
        bleu_score = sentence_bleu(reference, candidate)

        scorer = rouge_scorer.RougeScorer(['rouge1','rouge2','rougeL'], use_stemmer=True)
        rouge_scores = scorer.score(ground_truth, answer)

        return {
            "BLEU": round(bleu_score,4),
            "ROUGE-1": round(rouge_scores['rouge1'].fmeasure,4),
            "ROUGE-2": round(rouge_scores['rouge2'].fmeasure,4),
            "ROUGE-L": round(rouge_scores['rougeL'].fmeasure,4)
        }
