class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root

        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()

            node = node.children[char]

        node.is_end = True

    def dfs(self, node, word, results):
        if node.is_end:
            results.append(word)

        for char, child in node.children.items():
            self.dfs(child, word + char, results)

    def search_prefix(self, prefix):
        node = self.root

        for char in prefix:
            if char not in node.children:
                return []

            node = node.children[char]

        results = []

        self.dfs(node, prefix, results)

        return results