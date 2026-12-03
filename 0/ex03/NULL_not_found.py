from typing import Any
def NULL_not_found(object: Any) -> int:
    
    null_type = type(object)

    if object is None:
        print("Nothing :", object, null_type)

    elif null_type is float and object != object:
        print("cheese:", object, null_type)
    elif null_type is int and object == 0:
        print("Zero:", object, null_type)
    elif null_type is str and object == "":
        print("Empty:", object, null_type)
    elif null_type is bool and object is False:
        print("Fake:", object, null_type)

    else:
        print("Type not found")
        return 1
    
    return 0
    
