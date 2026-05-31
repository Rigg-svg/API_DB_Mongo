from fastapi import APIRouter, HTTPException
from pymongo.errors import DuplicateKeyError

from dataBase.mongo import get_collection
from models.Credential import CredentialModel

from logger import logger
from utils.objecteId_str import objectid_to_str

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/signup")
def create_credential(credential: CredentialModel):

    try:

        collection = get_collection("credentials")

        resultado = collection.insert_one(credential.model_dump(by_alias=True, exclude_none=True))

        created_credential = list(collection.find({
            "_id": resultado.inserted_id
        }))[0]

    except DuplicateKeyError:
        logger.warning(f"Intento de crear una credencial duplicada: {credential.email}")
        raise HTTPException(status_code=500)

    except Exception:
        logger.error(f"Error al crear la credenciales del usuario : {credential.email}")
        raise HTTPException(status_code=500)
    
    logger.info(f"Credencial creada exitosamente para el email: {credential.email}")

    return {
        "mensaje": "Credencial creada exitosamente",
        "Id": objectid_to_str(created_credential["_id"])
    }
