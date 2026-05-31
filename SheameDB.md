# MongoDB Schema — Dating App


# Collection: credentials

```txt

_id: ObjectId
email: String
password: String
createdAt: Date
updatedAt: Date

```

## Índices

```txt
email -> unique

```


----------

# Collection: users

```txt

_id: ObjectId
credentialId: ObjectId
firstName: String
lastName: String
bio: String
profilePhotos: [String]
birthDate: Date
gender: String
location:
{
    country: String
    city: String
    coordinates:
    {
        type: "Point",
        coordinates: [Number, Number]
    }
}
interests: [String]
isOnline: Boolean
lastSeenAt: Date
status: String (enum)
| active | banned | deleted
createdAt: Date
updatedAt: Date

```

## Índices

```txt

credentialId -> unique
location.coordinates -> 2dsphere
interests -> multikey
createdAt

```

## Referencias

```txt

credentialId -> credentials._id

```

----------

# Collection: matches

```txt

_id: ObjectId
users:
[
    ObjectId,
    ObjectId
]
status: String (enum)
| pending | matched | rejected | blocked
matchedBy: ObjectId
createdAt: Date
updatedAt: Date

```

----------

# Collection: messages

```txt

_id: ObjectId
conversationId: ObjectId
senderId: ObjectId
content: String
type: String (enum)
| text | image | audio
readBy:
[
    {
        userId: ObjectId
        readAt: Date
    }
]
createdAt: Date

```

## Índices

```txt

conversationId + createdAt
senderId
createdAt

```

## Referencias

```txt

conversationId -> conversations._id
senderId -> users._id
readBy.userId -> users._id

```

----------

# Collection: notifications

```txt

_id: ObjectId
type: String (enum)
| match | message | like
senderId: ObjectId
receiverId: ObjectId
referenceId: ObjectId
# Can reference:
# matches._id
# messages._id
# conversations._id
isRead: Boolean
createdAt: Date

```

## Índices

```txt

receiverId + isRead
createdAt

```

## Referencias

```txt

senderId -> users._id
receiverId -> users._id
referenceId -> dynamic reference

```

----------

# Relaciones Generales

```txt

credentials
    └── users

users
    └── matches

matches
    └── conversations

conversations
    └── messages

users
    └── notifications

```

----------


