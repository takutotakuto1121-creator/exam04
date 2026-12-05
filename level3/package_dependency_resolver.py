"""
Write a function that determines a valid package installation order
by resolving dependencies.
Use topological sorting to ensure dependencies are installed
before the packages that require them.

Your function must be declared as follows:

def package_dependency_resolver(
    packages: dict[str, list[str]]) -> list[str]:

The function should:
- Take a dictionary where keys are package names and
    values are lists of dependencies
- Return packages in installation order (dependencies first)
- Return empty list if no valid order exists (circular dependencies)
- Handle empty input and isolated dependency chains
- Ignore references to packages not in the input dictionary

Algorithm requirements:
- Use topological sorting (e.g., Kahn's algorithm)
- Process packages with no remaining dependencies first
- Ensure deterministic output when multiple valid orders exist

Examples:

Input: package_dependency_resolver({
    "app": ["database"],
    "database": ["driver"],
    "driver": []
})
Output: ["driver", "database", "app"]
# Dependencies: driver → database → app

Input: package_dependency_resolver({
    "A": [],
    "B": ["A"],
    "C": ["A", "B"]
})
Output: ["A", "B", "C"]
# A has no deps, B needs A, C needs both A and B

Input: package_dependency_resolver({})
Output: []
# Empty input

Input: package_dependency_resolver({
    "X": ["Y"],
    "Y": ["X"]
})
Output: []
# Circular dependency: X needs Y, Y needs X

Input: package_dependency_resolver({
    "web": [],
    "api": [],
    "frontend": ["web"],
    "backend": ["api"]
})
Output: ["api", "web", "backend", "frontend"]
# Two independent chains: api→backend and web→frontend

Edge cases to handle:
- Empty input: return empty list
- Packages with no dependencies: include in output first
- Multiple independent chains: process all chains
- Circular dependencies: return empty list
- Non-existent dependencies: ignore missing packages
- Self-dependencies: return empty list

Notes:
- For deterministic output, process packages alphabetically
    when choices exist
- A package cannot be installed until all its dependencies
    are installed
- If any circular dependency exists, no valid installation order
    is possible

Testing example:
python3 main.py
'{"app": ["database"], "database": ["driver"], "driver": []}'
# Expected output: driver database app

import json
packages = json.loads(
'{"app": ["database"], "database": ["driver"], "driver": []}')
result = package_dependency_resolver(packages)
print(' '.join(result))  # Output: driver database app
"""

def alphabet_sort(queue):
    return sorted(queue)

def popleft(queue):
    if len(queue) >= 2:
        result = queue[0]
        queue = queue[1:]
        return (result, queue)
    elif len(queue) == 1:
        result = queue[0]
        queue = []
        return (result, queue)
    else:
        return (None, None)

def package_dependency_resolver(
    packages: dict[str, list[str]]) -> list[str]:

    queue = []
    visited = []
    result = []

    for k, v in packages.items():
        cost = 0
        for part in v:
            if part not in packages.keys():
                pass
            elif part not in result:
                cost += 1
        if cost == 0:
            queue.append(k)

    # print(queue)

    queue = alphabet_sort(queue)
    while queue:
        curr, queue = popleft(queue)
        result.append(curr)
        visited.append(curr)
        new = []
        for k, v in packages.items():
            cost = 0

            for part in v:
                if part not in packages.keys():
                    pass
                elif part not in result:
                    cost += 1

            if cost == 0 and k not in visited and k not in queue and k != curr:
                new += [k]

        queue += alphabet_sort(new)

    if len(result) != len(packages):
        return []
    return result


if __name__ == "__main__":
    tests = [
        ({"app": ["database"],
        "database": ["driver"],
        "driver": []}),
        ({
    "A": [],
    "B": ["A"],
    "C": ["A", "B"]
}),
({
    "X": ["Y"],
    "Y": ["X"]
}),
({
    "web": [],
    "api": [],
    "frontend": ["web"],
    "backend": ["api"]
}),

    ]
    for a in tests:
        print(package_dependency_resolver(a))

    # list = [1, 2, 3]
    # print(popleft(list))
