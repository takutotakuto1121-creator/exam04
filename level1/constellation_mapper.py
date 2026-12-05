"""
Write a function that maps a constellation of stars onto a grid
and returns the visual representation as a list of strings.

Your function must be declared as follows:

def constellation_mapper(stars: list[tuple[int, int]], size: int) -> list[str]:

The function should:
- Take a list of star coordinates as tuples (row, col)
    and grid size as integer
- Return a list of strings representing the grid
- Stars are represented by '*' and empty spaces by '.'
- Grid coordinates start from (0, 0) at top-left
- Ignore coordinates outside the grid boundaries
- Handle duplicate coordinates (star appears only once)

Examples:

Input: constellation_mapper([(0, 0), (1, 1), (2, 2)], 3)
Output: ['*..', '.*.', '..*']

Input: constellation_mapper([(1, 1), (0, 1), (2, 1), (1, 0), (1, 2)], 3)
Output: ['.*.', '***', '.*.']

Input: constellation_mapper([], 2)
Output: ['..', '..']

Input: constellation_mapper([(0, 0), (0, 0), (1, 1)], 2)
Output: ['*.', '.*']

Input: constellation_mapper([(0, 0), (5, 5)], 3)
Output: ['*..', '...', '...']

Input: constellation_mapper([(1, 0), (1, 1), (1, 2)], 3)
Output: ['...', '***', '...']
"""

def constellation_mapper(stars: list[tuple[int, int]], size: int) -> list[str]:
    map = []
    size_org = size
    while size:
        part = "." * size_org
        map.append(part)
        size -= 1
    # print(map)

    for star in stars:
        y, x = star
        for i, part in enumerate(map):
            if i == y:
                if 0 <= x < len(part):
                    map[y] = map[y][:x] + "*" + map[y][x+1:]
    return map

if __name__ == "__main__":
    tests = [
        ([(0, 0), (1, 1), (2, 2)], 3),
        ([(1, 1), (0, 1), (2, 1), (1, 0), (1, 2)], 3),
        ([], 2),
        ([(0, 0), (0, 0), (1, 1)], 2),
        ([(0, 0), (5, 5)], 3),
        ([(1, 0), (1, 1), (1, 2)], 3)
    ]

    for a, b in tests:
        print(constellation_mapper(a, b))
