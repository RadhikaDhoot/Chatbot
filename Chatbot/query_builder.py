import re

def build_query(user_input: str) -> str:
    # user_input = user_input.lower()

    # if "entitlement" in user_input:
    #     # match = re.search(r"entitlement\s+(\S+)", user_input)
    #     # entitlement_id = match.group(1) if match else "defautlt_id"
    #     return """
    #     MATCH (e:Entitlement) 
    #     WHERE e.nativeId = '8a819b536cb81249016cb815544a0054'
    #     WITH e, apoc.convert.fromJsonMap(e.data) AS dataMap
    #     WHERE dataMap.`Environment Type` IN ['All','Production','Manager','HR','BRP']
    #     MATCH (e)-[:IS_RELATED_TO]->(u:User) 
    #     RETURN u, e
    #     """
    

    if any(word in user_input for word in ["application", "app", "artifact"]):
        parts = user_input.split("application", 1)
        ids_str = parts[1].strip() if len(parts) > 1 else ""
        nativeIds = [x.strip() for x in ids_str.split(",") if x.strip()]
        print(f"DEBUG: Extracted nativeIds - {nativeIds}")
        query = "MATCH (a:IDM_Artifact) AND a.nativeId IN $nativeIds RETURN a"
        return query, {"nativeIds": nativeIds}

    # if "application" in user_input:
    #     parts = user_input.split("application", 1)
    #     ids_str = parts[1].strip() if len(parts) > 1 else "default_app_id"
    #     nativeIds = [x.strip() for x in ids_str.split(",") if x.strip()]
    #     print(f"DEBUG: Extracted nativeId - {nativeIds}")
    #     query = "MATCH (a:IDM_Artifact) WHERE a.nativeId IN $nativeId RETURN a"
    #     return query, {"nativeId": nativeIds}
    
    if all(word in user_input for word in ["last", "assessment"]):
        parts = user_input.split("control", 1)
        controlId = parts[1].strip() if len(parts) > 1 else "default_app_id"
        print(f"DEBUG: Extracted controlId - {controlId}")
        query = """
        MATCH (task:`Assessment Task`) 
        WHERE task.`Control Id` = $controlId
        AND task.nativeStatus = 'Completed'
        RETURN task.nativeStatus AS NativeStatus, 
               apoc.convert.fromJsonMap(task.data)['Completed On'] AS CompletedOn
        """
        return query, {"controlId": controlId}

    if "account" in user_input:
        parts = user_input.split("account", 1)
        ids_str = parts[1].strip() if len(parts) > 1 else "default_app_id"
        nativeIds = [x.strip() for x in ids_str.split(",") if x.strip()]
        print(f"DEBUG: Extracted nativeId - {nativeIds}")
        query = "MATCH (a:Account) WHERE a.nativeId IN $nativeId RETURN a"
        return query, {"nativeId": nativeIds}
    
    if "entitlement" in user_input:
        parts = user_input.split("entitlement", 1)
        ids_str = parts[1].strip() if len(parts) > 1 else "default_app_id"
        nativeIds = [x.strip() for x in ids_str.split(",") if x.strip()]
        print(f"DEBUG: Extracted nativeId - {nativeIds}")
        query = "MATCH (a:Entitlement) WHERE a.nativeId IN $nativeId RETURN a"
        return query, {"nativeId": nativeIds}

    # Default query if nothing matches
    return "MATCH (n) RETURN n LIMIT 5"
