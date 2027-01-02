from collections import deque

graph = {
    "Helpdesk": ["Lobby", "IT"],
    "Lobby": ["Helpdesk", "Registration", "Library"],
    "IT": ["Helpdesk", "Fees"],
    "Registration": ["Lobby"],
    "Library": ["Lobby"],
    "Fees": ["IT"],
}

services = {
    "Registration": {
        "keys": ["register", "registration", "course", "enroll"],
        "reply": "Go to the Registration office with your student ID.",
    },
    "Library": {
        "keys": ["book", "books", "library", "borrow"],
        "reply": "Visit the Library counter to borrow or return books.",
    },
    "IT": {
        "keys": ["wifi", "login", "password", "portal"],
        "reply": "Go to the IT desk for Wi-Fi or portal issues.",
    },
    "Fees": {
        "keys": ["fee", "fees", "challan", "payment"],
        "reply": "Bring your fee challan to the Fees office.",
    },
}

def bfs(start, goal):
    q = deque([[start]])
    seen = {start}
    while q:
        path = q.popleft()
        node = path[-1]
        if node == goal:
            return path
        for nxt in graph[node]:
            if nxt not in seen:
                seen.add(nxt)
                q.append(path + [nxt])

queries = [
    "I need help with the library",
    "Where is the registration office?",
    "My wifi login failed",
    "How to make tea?",
]

for q in queries:
    words = q.lower().replace("?", "").replace(".", "").split()
    found = None
    for name, info in services.items():
        if any(w in info["keys"] for w in words):
            found = name
            break

    print("Query:", q)
    if found:
        path = bfs("Helpdesk", found)
        print("Service:", found)
        print("Route:", " -> ".join(path))
        print("Response:", services[found]["reply"])
    else:
        print("Service: Unknown")
        print("Response: Sorry, I could not match your query. Please visit the Helpdesk.")
    print()