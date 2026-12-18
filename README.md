# Next Word Prediction for Multiple Sentences

A small Python project that predicts the next word for multiple input sentences using an N-Gram (Markov Chain) model.

## Features
- Trains on multiple sentences
- Predicts top 3 next words with frequency
- Generates a complete sentence from a starting phrase
- Interactive mode to try your own sentence
- No external libraries required

## How to Run
```bash
python main.py
```

## Example Output
```
Input: 'i love'
  Predicted next words: ['machine (1)', 'deep (1)', 'artificial (1)']
  Generated sentence: i love machine learning is very interesting

Input: 'machine learning is'
  Predicted next words: ['very (1)']
  Generated sentence: machine learning is very interesting
```

## Concept Used
- Tokenization
- Unigram and Bigram model
- Dictionary with Counter for word frequency
- Most frequent next word is selected as prediction

## Technologies
- Python 3
