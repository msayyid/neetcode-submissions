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

            # base case 
            if i == len(word):
                if cur.is_end:
                    return True
                else:
                    # if no word exists, keep checking the other possibilities
                    continue
            
            if word[i] == ".":
                # if it is a wild card, we need to check all the possiblities
                # the current path could go
                for child in cur.children.values():
                    stack.append((child, i + 1))
                    # i + 1 because that is the next character we need to be checking 
                    # with the current wildcard child node
            else:
                # otherwise, the word[i] is a normal letter
                # we do the normal searching
                if word[i] in cur.children:
                    # basically if the current char is in the children of
                    # the current node, we will be appending it to the stack, no?
                    # not appending, moving the child, i assume
                    cur = cur.children[word[i]]
                    stack.append((cur, i + 1))
        return False
        
