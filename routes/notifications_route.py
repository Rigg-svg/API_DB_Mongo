from fastapi import APIRouter, HTTPException
from pymongo.errors import DuplicateKeyError

from dataBase.mongo import get_collection

from logger import logger
from models.Notification import NotificationModel
from utils.objecteId_str import objectid_to_str, str_to_objectid
from utils.objecteId_str import str_to_objectid



router = APIRouter(prefix="/notifications", tags=["Notifications"])

@router.get("/{user_id}")
def get_notifications(user_id: str):
    
    collection = get_collection("notifications")

    try:
        notifications = list(collection.find({
        "userIdTo": str_to_objectid(user_id),
        "isRead": False}, 
        { # projection - para excluir o incluir campos específicos en el resultado
            "_id": 0,
            "updatedAt": 0,
            "isRead": 0
            }
        ))

        print(notifications)

        for notification in notifications:
            notification["userIdTo"] = objectid_to_str(notification["userIdTo"])
            notification["userIdFrom"] = objectid_to_str(notification["userIdFrom"])
            notification["type"]["id"] = objectid_to_str(notification["type"]["id"])

        #notifications = NotificationResponseModel.model_validate(notifications) 

        logger.info(f"Notificaciones obtenidas exitosamente para el usuario: {user_id}")

    except Exception as e:

        logger.error(f"Error al obtener las notificaciones para el usuario: {user_id}")
        logger.error(f"Detalle del error: {e}")
        raise HTTPException(status_code=500)
    

    #cambiar el estado de la notificación a leído
    try:

        collection.update_many(
            {"userIdTo": str_to_objectid(user_id), "isRead": False},
            {"$set": {"isRead": True}}
        )

        logger.info(f"Notificaciones marcadas como leídas para el usuario: {user_id}")

    except Exception:
        logger.error(f"Error al marcar las notificaciones como leídas para el usuario: {user_id}")
        raise HTTPException(status_code=500)

    return {
        #devolver las notificaiones obtenidas
        "notificaciones": notifications,
        "mensaje": "Notificaciones obtenidas exitosamente",
    }


@router.post("/")
def create_notification(notification: NotificationModel):
    #from user user_id_from, user_id_to, type, content

    collection = get_collection("notifications")

    resultado = notification.model_dump(by_alias=True, exclude_none=True)

    try:
        resultado["userIdTo"] = str_to_objectid(resultado["userIdTo"])
        resultado["userIdFrom"] = str_to_objectid(resultado["userIdFrom"])

        if resultado["type"]["type"] == "match" or resultado["type"]["type"] == "message":
            resultado["type"]["id"] = str_to_objectid(resultado["type"]["id"])

    except Exception as e:
        logger.error(f"Error al procesar los userIds: {resultado}")
        logger.error(f"Detalle del error: {e}")
        raise HTTPException(status_code=500)

    try:
        query = collection.insert_one(resultado)

        logger.info(f"Notificación creada exitosamente para el usuario: {resultado['userIdTo']}")

    except DuplicateKeyError:
        logger.warning(f"Intento de crear una notificación duplicada: {resultado}")
        raise HTTPException(status_code=500)
    
    except Exception as e:
        logger.error(f"Error al crear la notificación: {resultado}")
        logger.error(f"Detalle del error: {e}")
        raise HTTPException(status_code=500)

    return {
        "mensaje": "Notificación creada exitosamente"
    }