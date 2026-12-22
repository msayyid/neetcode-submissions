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
        cur = self.root
        stack = []
        stack.append((cur, 0))

        while stack:
            cur, i = stack.pop()

            if i == len(word):
                if cur.is_end:
                    return True
                else:
                    continue

            if word[i] == ".":
                for child in cur.children.values():
                    stack.append((child, i + 1))

            # normal character case
            else:
                if word[i] in cur.children:
                    cur = cur.children[word[i]]
                    stack.append((cur, i + 1))
        return False