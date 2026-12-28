class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False


class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        cur = self.root
        for c in word:
            if c not in cur.children:
                cur.children[c] = TrieNode()
            cur = cur.children[c]
        cur.is_end = True


    def search(self, word: str) -> bool:
        stack = []
        # stack entry: the node, and the next character to check
        # Each child represents a possible continuation
        # of the current search path.

        cur = self.root
        i = 0 # pointer for the word
        stack.append((cur, i))
        while stack:
            cur, i = stack.pop()

            # we need a base case
            if i == len(word):
                if cur.is_end:
                    return True
                continue
            
            # then, we have two cases

            # if the current char is a dot
            # we need to keep track all the possible routes
            # so we push each one of them to the stack
            if word[i] == ".":
                # A wildcard can represent any single character,
                # so every child is a potential match.
                for child in cur.children.values():
                    stack.append((child, i + 1))
            
            else:
                # if the cur char is a normal letter
                # we do the simple usual search and moving
                if word[i] in cur.children:
                    stack.append((cur.children[word[i]], i + 1))
        return False









