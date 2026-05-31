from fastapi import APIRouter, HTTPException
from pymongo.errors import DuplicateKeyError

from dataBase.mongo import get_collection
from models.Message import MessageModel

from logger import logger
from utils.objecteId_str import objectid_to_str, str_to_objectid

router = APIRouter(prefix="/messages", tags=["Messages"])


@router.post("/")
def create_message(message: MessageModel):
    collection = get_collection("messages")

    resultado = message.model_dump(by_alias=True, exclude_none=True)

    try:
        resultado["senderId"] = str_to_objectid(resultado["senderId"])
        resultado["receiverId"] = str_to_objectid(resultado["receiverId"])

    except Exception:
        logger.error(f"Error al procesar los userIds: {resultado}")
        raise HTTPException(status_code=500)

    try:
        query = collection.insert_one(resultado)

        logger.info(f"Mensaje creado exitosamente para el usuario: {resultado['senderId']}")

    except DuplicateKeyError:
        logger.warning(f"Intento de crear un mensaje duplicado: {resultado}")
        raise HTTPException(status_code=500)

    except Exception:
        logger.error(f"Error al crear el mensaje: {resultado}")
        raise HTTPException(status_code=500)

    return {
        "mensaje": "Mensaje creado"
    }


@router.get("/{user_id}")
def get_messages(user_id: str):

    collection = get_collection("messages")

    try:
        messages = list(collection.find({
             "receiverId": str_to_objectid(user_id)
        }, 
        { # projection - para excluir o incluir campos específicos en el resultado
            "_id": 0,
            "updatedAt": 0
            }
        ))

        for message in messages:
            message["senderId"] = objectid_to_str(message["senderId"])
            message["receiverId"] = objectid_to_str(message["receiverId"])

        print(messages)

        logger.info(f"Mensajes obtenidos exitosamente para el usuario: {user_id}")

    except Exception:
        logger.error(f"Error al obtener los mensajes para el usuario: {user_id}")
        raise HTTPException(status_code=500)

    return {
        "mensaje": "Mensajes obtenidos exitosamente",
        "mensajes": messages
    }