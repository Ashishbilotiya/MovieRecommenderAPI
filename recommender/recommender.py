from model.load_models import MOVIES_SIMILARITY_SCORE, MOVIES


def MovieRecommenderFunc(movie_name):
    movie_index = None
    distances = None
    recommended_movies_index_list = None    
    try :
        movie_index = MOVIES[MOVIES["title"]==movie_name].index[0]
        distances = MOVIES_SIMILARITY_SCORE[movie_index]
        recommended_movies_index_list = sorted(list(enumerate(distances)) ,reverse =True ,key = lambda x:x[1])[1:5]
    except Exception as e :
        print("Error in finding recommendations:", e)
    data : list = []
    for index , score in recommended_movies_index_list :
        items: dict = {}
        items['movie_title'] = MOVIES.iloc[index].title
        items['poster_path'] = MOVIES.iloc[index].poster_path 
        data.append(items)
    return data     