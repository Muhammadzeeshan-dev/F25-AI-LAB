# Lab 7 Report - Rasikh Ali (42365)

## PEAS Table
| Component | Specification |
| :--- | :--- |
| Performance Measure | Correct office match, valid shortest BFS path, safe fallback, clear disclaimer |
| Environment | Static campus support graph and student text queries |
| Actuators | Print office name, route, fallback message, and disclaimer |
| Sensors | Student text query string |

## Environment Properties
- Partially observable (hidden user intent is not visible; only the text query is given).
- Deterministic (fixed rules and static graph always give the same output for the same query).

## Labs 1-6 Concept Mapping
- Lab 1 (AI Paradigms): Rule-based keyword matching instead of ML.
- Lab 2 (Agents): PEAS specification and environment properties.
- Lab 3-4 (Search): BFS finds the shortest path in the campus graph.
- Lab 5 (Game/Optimization): Simple hop-minimizing routing without adversarial search.
- Lab 6 (NLP): Lowercasing, punctuation removal, tokenization, and keyword matching.

## Captured Outputs (3 Queries Including 1 Unknown)
1. Query: Where can I get help with registration?
   Office: Registration
   Path: Helpdesk -> Lobby -> Registration
   Note: Not official university advice.

2. Query: My wifi login failed
   Office: IT
   Path: Helpdesk -> IT
   Note: Not official university advice.

3. Query: How to make tea?
   Office: Unknown (visit Helpdesk)
   Note: Not official university advice.

## Reflection
- Learned: How NLP cleaning, keyword rules, and BFS work together in one agent.
- Real use: Simple routing bots before using larger ML models.
- Limitation: Exact keyword matching misses typos or synonyms.
- Next time: Add synonym handling and weighted shortest paths.