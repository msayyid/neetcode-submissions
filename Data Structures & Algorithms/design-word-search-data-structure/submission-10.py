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
        cur = self.root
        i = 0
        stack.append((cur, i)) # node to explore, and next index to check
        while stack:
            cur, i = stack.pop()
            
            # base case
            if i == len(word):
                if cur.is_end:
                    return True
                continue
            
            if word[i] == ".":
                # the children of the current node all must be checked
                for child in cur.children.values():
                    stack.append((child, i + 1))
            else:
                # traverse the trie normally
                if word[i] in cur.children:
                    stack.append((cur.children[word[i]], i + 1))
        return False

        
