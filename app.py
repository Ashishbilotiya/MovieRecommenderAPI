from fastapi import FastAPI,HTTPException,Path
from fastapi.responses import JSONResponse
from model.load_models import MOVIES
from recommender.recommender import MovieRecommenderFunc
from schemas.recommend_response import RecommendResponse


MODEL_VERSION = "1.0.0"
app = FastAPI()

@app.get("/") 
def home():
    return JSONResponse(status_code=200,content={"message": "Welcome to the Movie Recommender API!"})
    
@app.get("/about")
def about():
    return JSONResponse(status_code=200,content={"message": "This API provides movie recommendations based on a given movie name."})    

@app.get("/health")
def health():
    content = {
        "status": "healthy",
        "model_version": MODEL_VERSION
    }
    return JSONResponse(status_code=200,content=content)

@app.get("/recommend_movies/{movie_name}", response_model=RecommendResponse)
def recommend_movies(movie_name: str = Path(..., description="The name of the movie to get recommendations for")):
    if(movie_name not in MOVIES["title"].values):
        raise HTTPException(status_code=404, detail="Movie not found")
    try :
        recommendations = MovieRecommenderFunc(movie_name)
        return JSONResponse(status_code=200,content={"recommendations": recommendations})
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating recommendations: {str(e)}")




        
