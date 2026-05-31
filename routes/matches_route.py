from fastapi import APIRouter, HTTPException
from pymongo.errors import DuplicateKeyError

from dataBase.mongo import get_collection

from logger import logger
from models.Match import MatchModel, MatchStatusUpdate
from utils.objecteId_str import str_to_objectid
from utils.objecteId_str import str_to_objectid

router = APIRouter(prefix="/matches", tags=["Matches"])

@router.post("/create")
def create_match(match: MatchModel):

    collection = get_collection("matches")

    resultado = match.model_dump(by_alias=True, exclude_none=True)

    try:
        resultado["matchedWith"] =  str_to_objectid(resultado["matchedWith"])
        resultado["matchedBy"] = str_to_objectid(resultado["matchedBy"])

    except Exception:
        logger.error(f"Error al procesar los IDs: {resultado}")
        raise HTTPException(status_code=500)

    try:
        query = collection.insert_one(resultado)

        logger.info(f"Match creado exitosamente entre los usuarios: {resultado['matchedWith']} y {resultado['matchedBy']}")

    except DuplicateKeyError:
        logger.warning(f"Intento de crear un match duplicado: {resultado}")
        raise HTTPException(status_code=500)
    
    except Exception:
        logger.error(f"Error al crear el match: {resultado}")
        raise HTTPException(status_code=500)

    id_created_match = query.inserted_id

    collectionUsers = get_collection("users")

    matchedBy_user_id = resultado["matchedBy"]

    try:
        saved_match = collectionUsers.update_one(
            {"_id": matchedBy_user_id},
            {"$addToSet": {"matches": id_created_match}}
        )

        if saved_match.matched_count == 0:
            logger.warning(f"Intento de actualizar un usuario no encontrado: {matchedBy_user_id}")
            collection.delete_one({"_id": id_created_match})
            raise HTTPException(status_code=500) 
        
        logger.info(f"Usuario actualizado exitosamente con el nuevo match: {matchedBy_user_id} - Match ID: {id_created_match}")

    except HTTPException:
        raise

    except Exception:
        collection.delete_one({"_id": id_created_match})
        logger.error(f"Error al actualizar el usuario: {matchedBy_user_id}")
        raise HTTPException(status_code=500)

    return {
        "mensaje": "Match creado exitosamente"
    }


@router.patch("/match/{match_id}")
def update_match_status(match_id: str, status: MatchStatusUpdate):

    collection = get_collection("matches")

    new_status = status.model_dump(exclude_none=True)

    try:
        result = collection.update_one(
            {"_id": str_to_objectid(match_id)},
            {"$set": {"status": new_status["status"]}}
        )

    except Exception:
        logger.error(f"Error al actualizar el estado del match: {match_id} - Nuevo estado: {status}")
        raise HTTPException(status_code=500)    
    
    if result.matched_count == 0:
        logger.warning(f"Intento de actualizar un match no encontrado: {match_id}")
        raise HTTPException(status_code=500)
    
    logger.info(f"Estado del match actualizado exitosamente: {match_id} - Nuevo estado: {status}")

    return {
        "mensaje": "Estado del match actualizado exitosamente"  
    }