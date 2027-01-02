"""LeetCode 206 — Reverse Linked List
Source: https://leetcode.com/problems/reverse-linked-list/
AI-assisted practice; not an official submission or claim of personal completion.

Save the next pointer before turning the current edge toward the already reversed prefix. At termination that prefix contains all original nodes in reverse order. O(n) time, O(1) auxiliary space; no new nodes allocated by the algorithm.
Run tests: python leetcode-206-reverse-linked-list.py --test
"""

from dataclasses import dataclass

@dataclass(eq=False)
class Node:
    val: int
    next: "Node | None" = None

def reverse_list(head):
    previous=None
    current=head
    while current is not None:
        following=current.next
        current.next=previous
        previous,current=current,following
    return previous


def test():

    assert reverse_list(None) is None
    for n in range(60):
        nodes=[Node(i%3) for i in range(n)]
        for a,b in zip(nodes,nodes[1:]):
            a.next=b
        rev=reverse_list(nodes[0] if nodes else None)
        cursor=rev
        for node in reversed(nodes):
            assert cursor is node
            cursor=cursor.next
        assert cursor is None
        restored=reverse_list(rev)
        for node in nodes:
            assert restored is node
            restored=restored.next
        assert restored is None


if __name__ == "__main__":
    import sys
    if "--test" in sys.argv:
        test()
        print("Tests passed")
