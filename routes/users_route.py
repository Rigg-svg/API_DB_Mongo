from fastapi import APIRouter, HTTPException
from pymongo.errors import DuplicateKeyError

from dataBase.mongo import get_collection

from logger import logger
from models.User import ProfileModel
from schema.pagination_filter_schema import PaginationFilterRequest
from utils.objecteId_str import objectid_to_str, str_to_objectid

router = APIRouter(prefix="/users", tags=["Users"])

@router.get("/get_info")
def get_user_info():
    return {
        "message": "Get user info endpoint"
    }

@router.post("/edit_info")
def save_info(data: ProfileModel):

    try:

        collection = get_collection("users")

        resultado = (data.model_dump(by_alias=True, exclude_none=True))

        resultado["credentialId"] = str_to_objectid(resultado["credentialId"]) # type: ignore

        collection.insert_one(resultado)

    except DuplicateKeyError:
        logger.warning(f"Intento de crear un perfil duplicado: {resultado}") #type: ignore
        raise HTTPException(status_code=500)

    except Exception as e:
        logger.error(f"Error al guardar la información de perfil: {resultado}") #type: ignore
        logger.error(f"Detalle del error: {e}")
        raise HTTPException(status_code=500)


    logger.info(f"Información de perfil guardada exitosamente para el credentialId: {resultado['credentialId']}") #type: ignore

    return {
        "mensaje": "Información de perfil guardada exitosamente",
    }

@router.post("/getAll") #get all users
def get_all_users(filter_request: PaginationFilterRequest):

    try:

        collection = get_collection("users")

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

        users = list(collection.find({}, projection)
        .skip(filter_request.skip)
        .limit(filter_request.limit))


        for user in users:
            user["_id"] = objectid_to_str(user["_id"])

        logger.info(f"Usuarios encontrados: {len(users)}")

        return users

    except Exception as e:
        logger.error(f"Error al obtener todos los usuarios: {e}")
        raise HTTPException(status_code=500)