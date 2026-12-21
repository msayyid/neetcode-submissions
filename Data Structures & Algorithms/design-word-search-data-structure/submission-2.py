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

        # each tuple represents an independent search state:
        # cur -> where we have already reached in the Trie
        # i -> index of the NEXT character we need to check
        stack.append((cur, 0))

        # iterative DFS using a stack (LIFO)
        # the most recently appended state is processed first,
        # allowing us to explore one path deeper while remembering
        # other unexplored paths in the stack
        while stack:
            cur, i = stack.pop()

            # base case: we have consumed all chars
            if i == len(word):
                
                # a complete matching word has been found
                if cur.is_end:
                    return True
                else:
                    # this path is only a prefix
                    # abandon it and explore the next available path
                    # we cannot return False yet because other
                    # possible matches may still be in the stack
                    continue
            # wildcard case
            # a dot represents exactly one arbitrary character
            if word[i] == ".":
                
                # every child is a possible route
                # store all possible routes so we can explore
                # them independently if one of them fails
                for child in cur.children.values():

                    # each child consumes the wildcard,
                    # so every route receives the same next index
                    stack.append((child, i + 1))

            # normal character case
            else:
                if word[i] in cur.children:

                    # move to the matching child node
                    cur = cur.children[word[i]]

                    # unlike a normal Trie traversal, our loop is 
                    # controlled by the stack, so moving cur alone
                    # is not enough. we must append the next state.

                    # because the stack follows LIFO, this state
                    # will be processed in the next iteration

                    # the node represents the char we have 
                    # already matched, while i + 1 points to the
                    # NEXT char that needs to be checked
                    stack.append((cur, i + 1))

                # if the next char doesn't exist, we append nothing.
                # the next iteration automatically explores another
                # available path stored in the stack (backtracking)
        return False