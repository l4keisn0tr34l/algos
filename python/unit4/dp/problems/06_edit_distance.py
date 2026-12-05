"""Problem: Edit Distance

Return the minimum number of single-character insertions, deletions, and
replacements needed to turn source into target. Each operation costs 1.

Example: source = 'kitten', target = 'sitting' -> 3.
Expected complexity: O(m*n) time, O(m*n) auxiliary space.
"""


def edit_distance(source, target):
    # TODO: initialize empty-prefix costs; consider insert/delete/replace.
    pass


if __name__ == "__main__":
    assert edit_distance("kitten", "sitting") == 3
    assert edit_distance("horse", "ros") == 3
    assert edit_distance("abc", "abc") == 0
    assert edit_distance("a", "b") == 1
    assert edit_distance("", "abc") == 3
    assert edit_distance("abc", "") == 3
    assert edit_distance("", "") == 0
    print("All tests passed")
