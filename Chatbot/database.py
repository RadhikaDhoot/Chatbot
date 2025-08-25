from neo4j import GraphDatabase

uri = "neo4j://192.168.1.169:7687"
username = "neo4j"
password = "passw0rd"
database = "nthree-cfx-graph-dev-docker"

driver = GraphDatabase.driver(uri, auth=(username, password))

def run_query(query: str, params: dict = None):
    with driver.session(database=database) as session:
        result = session.run(query, params or {})
        data = []
        for record in result:
            # Convert nodes/records into dicts
            row = {}
            for key, value in record.items():
                if hasattr(value, "items"):
                    row[key] = dict(value.items())
                else:
                    row[key] = value
            data.append(row)
        return data

def close():
    driver.close()
