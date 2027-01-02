from collections import deque

graph = {
    "Helpdesk": ["Lobby", "IT"],
    "Lobby": ["Helpdesk", "Registration", "Library"],
    "IT": ["Helpdesk", "Exams"],
    "Registration": ["Lobby", "Fees"],
    "Library": ["Lobby"],
    "Fees": ["Registration"],
    "Exams": ["IT"],
}

topics = {
    "Registration": ["register", "registration", "course"],
    "Fees": ["fee", "fees", "challan"],
    "IT": ["wifi", "login", "password"],
    "Library": ["book", "books", "library"],
    "Exams": ["exam", "exams", "roll"],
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
    "Where can I get help with registration?",
    "My wifi login failed",
    "How to make tea?",
]

for q in queries:
    words = q.lower().replace("?", "").split()
    place = None
    for office, keys in topics.items():
        if any(w in keys for w in words):
            place = office
            break

    print("Query:", q)
    if place:
        path = bfs("Helpdesk", place)
        print("Office:", place)
        print("Path:", " -> ".join(path))
    else:
        print("Office: Unknown (visit Helpdesk)")
    print("Note: Not official university advice.")
    print()