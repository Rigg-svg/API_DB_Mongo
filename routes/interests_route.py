from fastapi import APIRouter, HTTPException
from schema.pagination_filter_schema import ProfileFilterRequest
from utils.objecteId_str import objectid_to_str


from dataBase.mongo import get_collection

from logger import logger


router = APIRouter(prefix="/interests", tags=["Interests"])


@router.post("/profiles") #get all profiles with a specific interest
def get_profiles_by_interests(filter_request: ProfileFilterRequest):

    try: 

        collection = get_collection("users")
        
        query = {
            "interests": {
                "$in": filter_request.interests
            }
        }

        projection = {
        "_id": 1,
        "firstName": 1,
        "lastName": 1,
        "age": 1,
        "location": 1,
        "profilePhotos": 1,
        "bio": 1,
        "interests": 1
    }

        total_profiles = collection.count_documents(query)
        
        profiles = list(
            collection.find(query, projection)
            .skip(filter_request.skip)
            .limit(filter_request.limit)
        )

        for profile in profiles:
            profile["_id"] = objectid_to_str(profile["_id"])

        logger.info(f"Perfiles encontrados con los intereses {filter_request.interests}: {len(profiles)}")
        logger.info(f"Total de perfiles encontrados: {total_profiles}")

        return profiles
    
    except Exception as e:
        logger.error(f"Error al obtener perfiles por intereses: {e}")
        raise HTTPException(status_code=500)
    

@router.get("/getAll") #get all interests
def get_all_interests():

    collection = get_collection("interests") 

    try:
        interests = collection.distinct("interest")

        if not interests:
            logger.info("No se encontraron intereses en la base de datos.")
            raise HTTPException(status_code=500)
        
        logger.info(f"Intereses encontrados: {len(interests)}")

        return interests

    except Exception as e:
        logger.error(f"Error al obtener todos los intereses: {e}")
        raise HTTPException(status_code=500)
    
@router.get("/categories") #get all interest categories
def get_interest_categories():

    collection = get_collection("interests") 

    try:
        categories = collection.distinct("category")

        if not categories:
            logger.info("No se encontraron categorías de intereses en la base de datos.")
            raise HTTPException(status_code=500)
        
        logger.info(f"Categorías de intereses encontradas: {len(categories)}")

        return categories

    except Exception as e:
        logger.error(f"Error al obtener categorías de intereses: {e}")
        raise HTTPException(status_code=500)