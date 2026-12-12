# Chapter 6 — Breadth-First Search

[Program](main.py) · [Portfolio](../README.md)

## Test Results

### Finding people by skill

| Skill | Reachable from `you`? | Shortest distance | One shortest path |
| --- | --- | ---: | --- |
| Manufacturing | Yes | 2 hops | `you → bob → anuj` |
| Python | Yes | 3 hops | `you → claire → thom → diego` |

The first two `True` results mean I could reach someone with each skill. The program printed 2 hops for manufacturing and the path to Diego for Python. I also used the same functions to check the path to Anuj and the 3 hops to Diego.

### Ordering the assignment tasks

The last `True` shows that the task order worked. For example, I had to write the tests before I could create the classroom assignment.

### Program output

```text
True
True
2
['you', 'claire', 'thom', 'diego']
True
['create_repo_template', 'write_starter_code', 'write_tests', 'create_classroom_assignment', 'invite_students', 'grade_submissions']
```

## Reflection Questions

1. **Explain breadth-first search to someone who has never programmed.**

   If I need help with Python, I ask my friends first and then their friends. My queue is the list of people I plan to ask. I add new names at the end so I check the people closest to me first.

2. **Two people in your network each know the other. Walk through what happens without the `searched` set.**

   When I check Alice’s contacts, I add Bob to my list. When I check Bob’s contacts, I add Alice again. Without the `searched` set, I could keep checking the same two people forever if neither has the skill.

3. **Where does this show up in real software?**

   A social app can use this search to suggest people I might know. It starts with my friends and then checks their friends. Someone two steps away could be a suggestion if we aren’t already connected.
