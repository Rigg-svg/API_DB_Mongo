# Buenas prácticas MongoDB aplicadas

## 1. Separación de documentos grandes

Los mensajes NO están embebidos dentro de conversaciones.

Esto evita:

-   límite de 16MB
    
-   documentos gigantes
    
-   reescrituras costosas
    

----------

## 2. Referencias en vez de duplicación excesiva

Uso de ObjectId para:

-   users
    
-   conversations
    
-   matches
    
-   messages
    

----------

## 3. Índices pensados para consultas reales

Optimizado para:

-   chats recientes
    
-   búsqueda geográfica
    
-   matches
    
-   mensajes por conversación
    
-   notificaciones no leídas
    

----------

## 4. Preparado para escalar

Tu modelo ya está preparado para:

-   WebSockets
    
-   sharding futuro
    
-   millones de mensajes
    
-   multimedia
    
-   notificaciones en tiempo real
    

----------

# Recomendación importante

Para evitar matches duplicados:

```txt
users: [smallerObjectId, largerObjectId]

```

Siempre guarda los IDs ordenados.

Así evitas:

```txt
[userA, userB]
[userB, userA]

```

Porque Mongo los consideraría diferentes.

----------

# Recomendación avanzada

En messages, NO guardes:

```txt
username
profilePhoto

```

Solo guarda IDs.

Porque si el usuario cambia foto o nombre:

-   no tendrás que actualizar millones de mensajes
    
-   reduces duplicación
    
-   mantienes consistencia