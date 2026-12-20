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

        stack = [(self.root, 0)]
        while stack:
            cur, i = stack.pop()
            if i == len(word):
                if cur.is_end:
                    return True
                continue
            
            if word[i] == ".":
                # iterate through the children of the cur
                for node in cur.children.values():
                    stack.append((node, i + 1))
            
            else:
                if word[i] in cur.children:
                    stack.append((cur.children[word[i]], i + 1))
        return False
        
