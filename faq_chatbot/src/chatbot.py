import json
import os
import difflib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class FAQChatbot:
    def __init__(self, faqs_path):
        self.faqs_path = faqs_path
        self.load_database()

    def load_database(self):
        """Loads or re-loads the JSON dataset file from disk and trains vectors."""
        with open(self.faqs_path, 'r', encoding='utf-8') as f:
            self.faqs = json.load(f)
        
        # Extract questions and convert them to lowercase for matching
        self.questions = [item['question'].lower().strip() for item in self.faqs]
        
        # Initialize TF-IDF Vectorizer for standard matching
        self.vectorizer = TfidfVectorizer()
        self.tfidf_matrix = self.vectorizer.fit_transform(self.questions)

    def save_new_faq(self, question, answer):
        """Appends a freshly learned question-answer pair directly to the JSON file."""
        self.faqs.append({"question": question.strip(), "answer": answer.strip()})
        
        with open(self.faqs_path, 'w', encoding='utf-8') as f:
            json.dump(self.faqs, f, indent=4)
            
        # Re-initialize vectors dynamically in memory so it can answer immediately
        self.load_database()

    def get_response(self, user_query):
        cleaned_query = user_query.strip()
        
        # --- LIVE LEARNING TRIGGER ---
        # Checks if user is trying to teach the bot using 'learn:' keyword syntax
        if cleaned_query.lower().startswith("learn:"):
            try:
                # Expects format -> learn: question -> answer
                payload = cleaned_query[6:] # Strip out 'learn:'
                if "->" in payload:
                    q_part, a_part = payload.split("->", 1)
                    
                    # Save it permanently to disk
                    self.save_new_faq(q_part.lower(), a_part)
                    return f"🧠 Knowledge Base updated successfully! I have permanently learned that query. Try asking me: '{q_part.strip()}' right now!"
                else:
                    return "❌ Format error! To teach me, please use this syntax pattern: `learn: Your Question -> Your Answer`"
            except Exception as e:
                return f"❌ Internal error saving knowledge state: {str(e)}"

        # Lowercase for matching lookup
        lookup_query = cleaned_query.lower()

        # --- CLOSE MATCH FEATURE ENGINE ---
        close_matches = difflib.get_close_matches(lookup_query, self.questions, n=1, cutoff=0.7)
        if close_matches:
            matched_question = close_matches[0]
            index = self.questions.index(matched_question)
            return self.faqs[index]['answer']
            
        # --- FALLBACK TO TF-IDF / COSINE SIMILARITY ---
        query_vector = self.vectorizer.transform([lookup_query])
        similarity_scores = cosine_similarity(query_vector, self.tfidf_matrix).flatten()
        max_idx = similarity_scores.argmax()
        
        if similarity_scores[max_idx] > 0.2:
            return self.faqs[max_idx]['answer']
            
        return "I am sorry, I couldn't find a close match for that question in my database. You can teach me by typing: `learn: Your Question -> Your Answer`"