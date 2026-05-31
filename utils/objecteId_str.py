from bson import ObjectId

def objectid_to_str(oid: ObjectId) -> str:
    """Convierte un ObjectId a su representación en string."""
    return str(oid)

def str_to_objectid(s: str) -> ObjectId:
    """Convierte una cadena a un ObjectId."""
    return ObjectId(s)