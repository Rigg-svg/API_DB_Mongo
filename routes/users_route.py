from fastapi import APIRouter, HTTPException
from pymongo.errors import DuplicateKeyError

from dataBase.mongo import get_collection

from logger import logger
from models.User import ProfileModel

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