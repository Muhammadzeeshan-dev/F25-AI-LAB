# Lab 8 Report - Student Campus Guide (Mid-Term Preparation)
**Course:** CAI601400 - Artificial Intelligence Lab  
**Student Name:** Muhammad Zeeshan  
**Roll Number:** SU92-BSSEM-S25-041 | **Section:** 4A

## 1. PEAS Specification
| Component | Description |
| :--- | :--- |
| Performance Measure | Correct service match, valid shortest BFS route, helpful response, safe fallback |
| Environment | Static campus graph and student text queries |
| Actuators | Print service name, route, response, or fallback message |
| Sensors | Raw student query text |

**Environment Type:**
- Partially observable (only the text query is visible, not hidden student intent).
- Deterministic (fixed rules and static graph always give the same output).

## 2. Campus Graph Sketch
- Helpdesk -- Lobby, IT
- Lobby -- Helpdesk, Registration, Library
- IT -- Helpdesk, Fees
- Registration -- Lobby
- Library -- Lobby
- Fees -- IT

*(Total: 6 nodes, 4 services)*

## 3. Labs 1-7 Concept Mapping
- **Lab 1 (AI Paradigms):** Rule-based system using explicit keyword rules.
- **Lab 2 (Agents):** PEAS description and environment properties.
- **Lab 3-4 (Search):** BFS finds the shortest hop route from Helpdesk to target service.
- **Lab 5 (Optimization/Game Search):** Hop-minimizing routing without adversarial search.
- **Lab 6 (NLP):** Lowercasing, punctuation removal, tokenization, and keyword matching.
- **Lab 7 (Integration):** Combines agent design, NLP, and BFS in one program.

## 4. Captured Outputs (3 Recognized + 1 Unknown Query)
1. **Query:** I need help with the library
   **Service:** Library
   **Route:** Helpdesk -> Lobby -> Library
   **Response:** Visit the Library counter to borrow or return books.

2. **Query:** Where is the registration office?
   **Service:** Registration
   **Route:** Helpdesk -> Lobby -> Registration
   **Response:** Go to the Registration office with your student ID.

3. **Query:** My wifi login failed
   **Service:** IT
   **Route:** Helpdesk -> IT
   **Response:** Go to the IT desk for Wi-Fi or portal issues.

4. **Query:** How to make tea?
   **Service:** Unknown
   **Response:** Sorry, I could not match your query. Please visit the Helpdesk.

## 5. Mid-Term Revision Checklist
- [x] Difference between rule-based and data-driven AI
- [x] Writing PEAS and identifying observable/deterministic environments
- [x] Drawing a graph and tracing BFS step-by-step
- [x] Basic NLP text cleaning and tokenization
- [x] Handling unknown inputs safely with a fallback message
- [x] Explaining how agent, search, and NLP connect during viva

## 6. Reflection
- **Easiest part:** Keyword matching using Python dictionaries.
- **Most debugging:** Making sure punctuation like `?` does not break keyword matching.
- **Improvement before mid-term:** Practice tracing BFS queue and visited set on paper.