import os
from fastapi import FastAPI
from fastapi.concurrency import asynccontextmanager

from dataBase.mongo import check_connection
from logger import logger

from routes.auth_route import router as auth_router
from routes.matches_route import router as matches_router
from routes.messages_routes import router as messages_router
from routes.notifications_route import router as notifications_router
from routes.users_route import router as users_router
from routes.interests_route import router as interests_router

os.makedirs("logs", exist_ok=True)

@asynccontextmanager
async def lifespan(app: FastAPI): 

    # ...startup...
    logger.info("Iniciando Servidor FastAPI...")
    
    #Verifica la conexión a MongoDB cuando inicia la API
    check_connection()
    logger.info("Conexión a MongoDB verificada exitosamente.")

    yield

    # ...shutdown...
    logger.info("Servidor FastAPI detenido.")

app = FastAPI(
    lifespan=lifespan, 
    title="API de Citas", 
    description="API para una aplicación de citas tipo Tinder", 
    version="1.0.0",
    middleware=[] #cors, limiter, etc. se pueden agregar aquí - Armarlos en un módulo aparte y luego importarlos aquí para mantener el código organizado
    ) 

#limiter
#cors
#logger
#headers

'''

@app.post("/signup")
def create_credential(credential: CredentialModel):

    try:

        collection = get_collection("credentials")

        resultado = collection.insert_one(credential.model_dump(by_alias=True, exclude_none=True))

        created_credential = collection.find_one({
            "_id": resultado.inserted_id
        })

    except DuplicateKeyError:
        logger.warning(f"Intento de crear una credencial duplicada: {credential.email}")
        raise HTTPException(status_code=500)

    except Exception:
        logger.error(f"Error al crear la credenciales del usuario : {credential.email}")
        raise HTTPException(status_code=500)
    
    logger.info(f"Credencial creada exitosamente para el email: {credential.email}")

    return {
        "mensaje": "Credencial creada exitosamente",
        "Id": objectid_to_str(created_credential["_id"]) # type: ignore
    }


@app.post("/edit_info")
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


@app.post("/match")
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


@app.get("/notifications/{user_id}")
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


@app.post("/notifications")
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


@app.post("/messages")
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


@app.get("/messages/{user_id}")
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

@app.patch("/match/{match_id}")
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

'''

@app.get("/", tags=["Root"])
def read_root():
    return {"mensaje": "Hola, FastAPI!",
                
    }

app.include_router(auth_router)
app.include_router(matches_router)
app.include_router(messages_router)
app.include_router(notifications_router)
app.include_router(users_router)
app.include_router(interests_router)