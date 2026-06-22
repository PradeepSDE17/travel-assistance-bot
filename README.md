# Travel Assistance Bot

## Project Overview

Travel Assistance Bot is a lightweight AI-powered travel assistant developed using Python, Pandas, NumPy, and Scikit-Learn.

The system helps users find travel-related information by searching a curated travel FAQ knowledge base and returning the most relevant answer.

Unlike Large Language Models (LLMs), this project does not generate answers from scratch. Instead, it retrieves the most relevant answer from a travel dataset using TF-IDF vectorization and Cosine Similarity.

The project works completely offline and does not require any external APIs, API keys, cloud services, or GPU resources.

---

# Problem Statement

Travel agencies receive hundreds of repetitive customer questions every day.

Examples:

* Best time to visit Tirumala?
* Budget for a Maldives trip?
* Suggest a Kerala itinerary.
* Best honeymoon destinations in India?
* Do Indians need a visa for Thailand?
* Recommend a hill station in India.

Answering these questions repeatedly requires time and human effort.

The objective of this project is to automate basic travel query handling through a lightweight question-answering system.

---

# Solution

The Travel Assistance Bot uses a Retrieval-Based Question Answering approach.

Instead of generating responses, the system:

1. Loads a travel FAQ dataset.
2. Converts questions into numerical vectors.
3. Compares the user's question with stored questions.
4. Finds the most relevant match.
5. Returns the corresponding answer.

Benefits:

* Fast response time
* No training required
* No API cost
* Offline support
* Easy maintenance
* Explainable architecture

---

# Key Features

* Travel FAQ Question Answering
* Destination Recommendations
* Temple Information
* Tourist Place Suggestions
* Honeymoon Recommendations
* Family Trip Recommendations
* Adventure Travel Suggestions
* Visa FAQs
* Budget Planning FAQs
* Hotel FAQs
* Packing Tips
* Offline Execution
* Confidence-Based Answer Selection
* Bigram Support using N-Grams
* Interactive Command-Line Interface

---

# Dataset

Dataset File:

```text
travel_faq_production.csv
```

Dataset Structure:

```csv
Category,Question,Answer,State
```

Example:

```csv
South India Temples,Best season for Balaji Darshan?,Winter months are the most comfortable season for pilgrimage.,Andhra Pradesh

Budget FAQs,Budget for Maldives trip?,₹80,000 to ₹1,50,000 depending on season and resort category.,International
```

---

# Categories Covered

The dataset contains travel-related FAQs from multiple categories:

1. India Temples
2. India Tourist Places
3. Hill Stations
4. Beaches
5. International Destinations
6. Visa FAQs
7. Budget FAQs
8. Hotels
9. Packing Tips
10. Family Trips
11. Honeymoon Trips
12. Adventure Trips

---

# System Architecture

```text
Travel FAQ Dataset
         │
         ▼
Load CSV Dataset
         │
         ▼
TF-IDF Vectorization
         │
         ▼
Generate Question Vectors
         │
         ▼
Store Vector Space
         │
         ▼
User Question
         │
         ▼
Convert Query To Vector
         │
         ▼
Cosine Similarity
         │
         ▼
Find Best Match
         │
         ▼
Confidence Check
         │
         ▼
Return Answer
```

---

# Internal Working

Step 1

Load travel_faq_production.csv

↓

Step 2

Convert all stored questions into TF-IDF vectors

↓

Step 3

Store vectors in memory

↓

Step 4

User enters a travel question

↓

Step 5

Convert user query into a TF-IDF vector

↓

Step 6

Calculate cosine similarity between the query and all stored questions

↓

Step 7

Rank results by similarity score

↓

Step 8

Select the highest-confidence match

↓

Step 9

Return the corresponding answer

---

# What is TF-IDF?

TF-IDF stands for:

Term Frequency – Inverse Document Frequency

TF-IDF is a text vectorization technique used in Information Retrieval and Natural Language Processing.

Its purpose is to determine how important a word is within a collection of documents.

Example:

Question:

```text
What is the best time to visit Tirumala?
```

Important word:

```text
Tirumala
```

Less important words:

```text
what
is
the
to
visit
```

TF-IDF assigns higher importance to unique words and lower importance to common words.

This helps the system focus on meaningful travel-related keywords.

---

# What are N-Grams?

The project uses:

```python
ngram_range=(1,2)
```

This means the vectorizer learns:

Unigrams:

```text
balaji
darshan
travel
package
```

Bigrams:

```text
balaji darshan
travel package
visa policy
kerala itinerary
```

Without N-Grams:

```text
Balaji
Darshan
```

are treated as separate words.

With N-Grams:

```text
Balaji Darshan
```

becomes a meaningful phrase.

This significantly improves travel-query matching.

---

# What is Cosine Similarity?

Cosine Similarity is a mathematical technique used to measure how similar two vectors are.

Example:

User Question:

```text
Best season for Tirumala?
```

Dataset Question:

```text
What is the best time to visit Tirumala?
```

Similarity Score:

```text
0.92
```

A higher score indicates stronger similarity.

The system selects the FAQ with the highest similarity score.

---

# Confidence Threshold

The bot uses a confidence threshold to avoid incorrect answers.

Example:

```text
User Query:
Best adventure place
```

If similarity score is very low:

```text
0.20
```

The system can reject the answer rather than returning irrelevant information.

Benefits:

* Reduces incorrect responses
* Improves reliability
* Better user experience
* More professional behavior

---

# Why TF-IDF Instead of an LLM?

This project intentionally uses TF-IDF because:

* No training required
* No GPU required
* No API costs
* Fast execution
* Easy to understand
* Easy to maintain
* Ideal for FAQ datasets

For travel-agency FAQ systems, retrieval-based approaches are often sufficient and cost-effective.

---

# Why No API Key?

This project does not use:

* OpenAI API
* Gemini API
* Claude API
* External LLM Services

Reason:

All answers are retrieved directly from the travel knowledge base.

Benefits:

* Offline support
* Zero API cost
* Fast response time
* Complete control over answers

---

# Why No Vector Database?

The project stores vectors directly in memory.

For datasets containing hundreds or a few thousand FAQs, this approach is efficient and simple.

Large-scale systems may use:

* ChromaDB
* Pinecone
* Qdrant
* Milvus

For this prototype, a CSV dataset with in-memory vector storage is sufficient.

---

# Project Structure

```text
travel_assistance_bot/
│
├── travel_faq_production.csv
├── travel_bot.py
├── requirements.txt
├── README.md
└── screenshots/
```

---

# Installation

Install dependencies:

```bash
pip install pandas numpy scikit-learn
```

---

# Run The Project

```bash
python travel_bot.py
```

---

# Example Queries

```text
Best time to visit Tirumala?
```

```text
Budget for Maldives trip?
```

```text
Suggest a Kerala itinerary
```

```text
Best honeymoon destinations in India
```

```text
Recommend a hill station in India
```

```text
Best adventure destinations in India
```

---

# Sample Output

Question:

```text
Best season for Balaji Darshan?
```

Answer:

```text
Winter months are the most comfortable season for pilgrimage.
```

Category:

```text
South India Temples
```

Region:

```text
Andhra Pradesh
```

---

# Future Enhancements

Future versions may include:

* Sentence Transformers
* Embeddings-Based Retrieval
* ChromaDB Integration
* Semantic Search
* RAG Architecture
* Voice Assistant Support
* Streamlit Web Interface
* Personalized Trip Planning
* Hotel Recommendation Engine

---

# Conclusion

Travel Assistance Bot demonstrates how a lightweight retrieval-based AI system can answer travel-related queries efficiently without requiring Large Language Models or external APIs.

The system uses:

* TF-IDF Vectorization
* N-Grams
* Cosine Similarity
* Confidence Thresholding

to identify the most relevant travel FAQ and return the corresponding answer.

This makes the solution fast, cost-effective, explainable, and suitable for travel agencies handling repetitive customer questions.
