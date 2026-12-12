"""
Lab: Six Degrees -- Graph Modeling & Breadth-First Search
Chapter 6 concepts: representing a network as a graph (dict of lists),
and using a queue-based BFS to answer "is there a path?" and
"what's the shortest path?", plus a topological sort mini-exercise.
"""

import collections


# ---------------------------------------------------------------------------
# PART 1 DATA: a small professional/social network
# graph["you"] = ["alice", "bob", "claire"]  <-- book's exact pattern
# NOTE: this graph deliberately contains a CYCLE (peggy -> you) so that
# your search() function MUST use a `searched` set or it will hang forever!
# ---------------------------------------------------------------------------
network = {
    "you": ["alice", "bob", "claire"],
    "alice": ["peggy"],
    "bob": ["anuj", "peggy"],
    "claire": ["thom", "jonny"],
    "peggy": ["you", "maria"],
    "anuj": [],
    "thom": ["diego"],
    "jonny": ["sam"],
    "maria": ["lee"],
    "diego": [],
    "sam": [],
    "lee": [],
}

# Which skill(s) each person has. Used by person_has_skill().
skills = {
    "you": ["project_management"],
    "alice": ["design"],
    "bob": ["sales"],
    "claire": ["marketing"],
    "peggy": ["finance"],
    "anuj": ["manufacturing"],
    "thom": ["design"],
    "jonny": ["sales"],
    "maria": ["manufacturing"],
    "diego": ["python"],
    "sam": ["python"],
    "lee": ["manufacturing"],
}


def person_has_skill(name, skill_to_find):
    """
    Return True if `name` has `skill_to_find` in the skills dict, else False.
    This is the book's `person_is_seller` analog.
    """
    person_skills = skills.get(name, [])
    return skill_to_find in person_skills


def search(start_name, skill_to_find):
    """
    Breadth-first search over `network` starting at start_name.
    Return True if some person reachable from start_name has skill_to_find,
    otherwise return False.
    """
    search_queue = collections.deque()

    search_queue.extend(network[start_name])

    searched = set()

    while search_queue:
        person = search_queue.popleft()

        if person not in searched:

            if person_has_skill(person, skill_to_find):
                return True

            search_queue.extend(network[person])

            searched.add(person)

    return False


# ---------------------------------------------------------------------------
# PART 2: shortest path (degree of separation), not just True/False
# ---------------------------------------------------------------------------
def search_shortest_path(start_name, skill_to_find):
    """
    Same idea as search(), but return the SHORTEST number of hops (int)
    from start_name to the first person with skill_to_find.
    Return -1 if no one in the network has the skill.
    """
    search_queue = collections.deque()

    for neighbor in network[start_name]:
        search_queue.append((neighbor, 1))

    searched = set()

    while search_queue:
        person, distance = search_queue.popleft()

        if person not in searched:

            if person_has_skill(person, skill_to_find):
                return distance

            for neighbor in network[person]:
                search_queue.append((neighbor, distance + 1))

            searched.add(person)

    return -1


def search_with_path(start_name, skill_to_find):
    """
    BONUS/stretch: same as search_shortest_path, but also reconstruct and
    return the actual path as a list of names.
    """
    search_queue = collections.deque()

    searched = set()

    came_from = {}

    for neighbor in network[start_name]:
        search_queue.append(neighbor)
        came_from[neighbor] = start_name

    while search_queue:
        person = search_queue.popleft()

        if person not in searched:

            if person_has_skill(person, skill_to_find):

                path = [person]

                current = person

                while current != start_name:
                    current = came_from[current]
                    path.append(current)

                path.reverse()

                return path

            for neighbor in network[person]:

                if neighbor not in came_from and neighbor != start_name:
                    came_from[neighbor] = person
                    search_queue.append(neighbor)

            searched.add(person)

    return []


# ---------------------------------------------------------------------------
# PART 3: topological sort mini-exercise
# ---------------------------------------------------------------------------
dependency_graph = {
    "create_repo_template": [],
    "write_starter_code": ["create_repo_template"],
    "write_tests": ["write_starter_code"],
    "create_classroom_assignment": ["write_starter_code", "write_tests"],
    "invite_students": ["create_classroom_assignment"],
    "grade_submissions": ["invite_students"],
}

proposed_order = [
    "create_repo_template",
    "write_starter_code",
    "write_tests",
    "create_classroom_assignment",
    "invite_students",
    "grade_submissions",
]


def is_valid_order(order, dep_graph):
    """
    Return True if `order` is a valid topological ordering of dep_graph.
    """
    positions = {}

    for index in range(len(order)):
        positions[order[index]] = index

    for step in dep_graph:

        for dependency in dep_graph[step]:

            if positions[dependency] > positions[step]:
                return False

    return True


def topological_sort(dep_graph):
    """
    Return a valid topological ordering of dep_graph.
    """
    order = []

    while len(order) < len(dep_graph):

        for step in dep_graph:

            if step not in order:

                dependencies = dep_graph[step]

                all_done = True

                for dependency in dependencies:
                    if dependency not in order:
                        all_done = False

                if all_done:
                    order.append(step)

    return order


if __name__ == "__main__":
    # Part 1: is there a path to someone in manufacturing?
    found_manufacturing = search("you", "manufacturing")
    print(found_manufacturing)

    # Part 1: is there a path to someone who knows python?
    found_python = search("you", "python")
    print(found_python)

    # Part 2: shortest path (degree of separation) to someone in manufacturing
    distance_manufacturing = search_shortest_path("you", "manufacturing")
    print(distance_manufacturing)

    # Part 2 bonus: actual path to someone who knows python
    path_to_python = search_with_path("you", "python")
    print(path_to_python)

    # Part 3: check whether the proposed ordering is valid
    order_is_valid = is_valid_order(proposed_order, dependency_graph)
    print(order_is_valid)

    # Part 3: compute a topological ordering ourselves
    computed_order = topological_sort(dependency_graph)
    print(computed_order)