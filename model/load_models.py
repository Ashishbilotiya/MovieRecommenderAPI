import pickle 
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


movies_MODEL_PATH = os.path.join(BASE_DIR, "movies.pkl")
movies_similarity_score_MODEL_PATH = os.path.join(BASE_DIR, "movies_similarity_score.pkl")



def load_movies():
    movies = None
    if movies is None:
        with open(movies_MODEL_PATH, "rb") as f:
            movies = pickle.load(f)
    return movies

def load_movies_similarity_score():
    movies_similarity_score = None
    if movies_similarity_score is None:
        with open(movies_similarity_score_MODEL_PATH, "rb") as f:
            movies_similarity_score = pickle.load(f)
    return movies_similarity_score


MOVIES = load_movies()
MOVIES_SIMILARITY_SCORE = load_movies_similarity_score()


